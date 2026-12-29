#!/bin/bash
# Publish the branches of the private repository (origin) to GitHub (upstream).
#
#   ./publish.sh          check only: show what is new, look for secrets
#   ./publish.sh --push   same checks, then ask and push
#
# Only the state of origin is published, never local commits. Nothing is ever
# forced: if GitHub has commits that origin does not have, the script stops.
#
# Take over a pull request from GitHub (keep its commits, do not squash):
#   git fetch upstream pull/<number>/head && git switch <branch>
#   git merge FETCH_HEAD && git push origin <branch>
# After the next publish GitHub shows the pull request as merged.
set -euo pipefail

BRANCHES=(master cmk2.3 cmk2.5 cmk3.0)
MAX_SIZE=1000000

PUSH=0; IGNORE=0
for a in "$@"; do case $a in
    --push) PUSH=1 ;;
    --ignore-findings) IGNORE=1 ;;      # only after looking at every finding
    *) sed -n '2,13s/^# \{0,1\}//p' "$0"; exit 2 ;;
esac; done

cd "$(git rev-parse --show-toplevel)"
URL=$(git remote get-url upstream)      # pushing by remote name is disabled on purpose
PRIVATE_HOST=$(git remote get-url origin | sed -nE 's#^(https?|ssh)://([^/@]*@)?([^/:]+).*#\3#p')
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT

git fetch -q --prune origin
git fetch -q --prune upstream

# --- What is new? -----------------------------------------------------------
REFS=(); NEW=(); STOP=0
for b in "${BRANCHES[@]}"; do
    sha=$(git rev-parse -q --verify "refs/remotes/origin/$b") || { echo "$b: missing on origin"; exit 1; }
    if old=$(git rev-parse -q --verify "refs/remotes/upstream/$b"); then
        if [ "$old" = "$sha" ]; then echo "$b: up to date"; continue; fi
        if ! git merge-base --is-ancestor "$old" "$sha"; then
            echo "$b: GitHub has commits that are missing on origin, merge them first:"
            git log --format='    %h %an: %s' "$sha..$old"
            STOP=1; continue
        fi
        echo "$b: $(git rev-list --count "$old..$sha") new commit(s)"
    else
        echo "$b: new branch"
    fi
    git log --format='    %h %cs %an: %s' "$sha" --not --remotes=upstream
    REFS+=("$sha:refs/heads/$b"); NEW+=("$sha")
done
[ $STOP = 0 ] || exit 1
[ ${#REFS[@]} -gt 0 ] || { echo "Nothing to publish."; exit 0; }

# --- Look for secrets, private addresses and large files --------------------
SECRETS='BEGIN [A-Z ]*PRIVATE KEY|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[0-9A-Z]{16}|xox[abp]-[0-9A-Za-z-]{10,}|https?://[^/ :@"]+:[^/ @"]+@|(password|passwd|passwort|kennwort|secret|token|api_?key|community)["'\'']?[ ]*(=|:)[ ]*["'\''][^"'\'' ]{6,}["'\'']'
[ -z "$PRIVATE_HOST" ] || SECRETS+="|${PRIVATE_HOST//./\\.}"

# Added lines and commit messages, each with commit and file
git log -p --cc -U0 -M --no-color --format='commit %h%n%B' "${NEW[@]}" --not --remotes=upstream > "$TMP/log"
LC_ALL=C awk '/^commit [0-9a-f]+$/ {c=$2; f="(message)"; next}
     /^\+\+\+ / {f=substr($0,7); next}
     /^-/ {next}
     {print c " " f ": " $0}' "$TMP/log" > "$TMP/lines"
LC_ALL=C grep -aiE -- "$SECRETS" "$TMP/lines" | cut -c1-200 > "$TMP/findings" || true

# New files: size, and the content of the MKPs (gzip around plain tar files)
git rev-list --objects "${NEW[@]}" --not --remotes=upstream \
    | git cat-file --batch-check='%(objecttype) %(objectname) %(objectsize) %(rest)' > "$TMP/objects"
while read -r type id size path; do
    [ "$type" = blob ] || continue
    [ "$size" -le $MAX_SIZE ] || echo "large file ($size bytes): $path" >> "$TMP/findings"
    case $path in
        *.mkp)
            git cat-file blob "$id" | gzip -dc | tr '\0' '\n' > "$TMP/mkp" || { echo "unreadable MKP: $path" >> "$TMP/findings"; continue; }
            LC_ALL=C grep -aiE -- "$SECRETS" "$TMP/mkp" | cut -c1-160 | sed "s|^|in $(basename "$path"): |" >> "$TMP/findings" || true ;;
        *.gz|*.tgz|*.zip|*.7z|*.msi|*.exe) echo "archive, content not checked: $path" >> "$TMP/findings" ;;
    esac
done < "$TMP/objects"

if [ -s "$TMP/findings" ]; then
    echo; echo "Please check these findings:"; sed 's/^/    /' "$TMP/findings"
    if [ $IGNORE = 0 ]; then echo "Stopped. If all of them are harmless: --ignore-findings"; exit 1; fi
else
    echo; echo "No secrets, private addresses or large files found."
fi

# --- Publish ----------------------------------------------------------------
echo "Target: $URL"
if [ $PUSH = 0 ]; then echo "Check only, nothing was pushed. Publish with: ./publish.sh --push"; exit 0; fi
read -r -p "Publish ${#REFS[@]} branch(es) for everyone to see? Type 'yes': " answer || answer=
[ "$answer" = yes ] || { echo "Aborted, nothing was pushed."; exit 1; }
git push --atomic "$URL" "${REFS[@]}"

git fetch -q upstream
for r in "${REFS[@]}"; do
    [ "$(git rev-parse "refs/remotes/upstream/${r#*:refs/heads/}")" = "${r%%:*}" ] || { echo "${r#*:refs/heads/}: differs on GitHub"; exit 1; }
done
echo "Published."
