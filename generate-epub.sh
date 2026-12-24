#!/usr/bin/env bash

set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")"

generate_from_stdin() {
  local outfile="$1"
  local language="$2"

  echo "Generating '$language' ..."

  pandoc --metadata-file=epub-metadata.yaml --metadata=lang:"$language" --from=markdown -o "$outfile"

  echo "Done! You can find the '$language' book at ./$outfile"
}

generate_with_solutions() (
  local tmpfile
  tmpfile="$(mktemp "${TMPDIR:-/tmp}/system-design-primer-epub-generator.XXXXXX")"
  trap 'rm -f "$tmpfile"' EXIT

  cat ./README.md > "$tmpfile"

  for dir in ./solutions/system_design/*; do
    case "$dir" in *template*|*__init__.py*) continue;; esac
    [[ -d "$dir" && -f "$dir/README.md" ]] || continue
    printf '\n\n' >> "$tmpfile"
    sed \
      -e 's|\.\./\.\./\.\./images/|images/|g' \
      -e 's|\.\./\.\./\.\./README\.md#|#|g' \
      -e 's|\.\./scaling_aws/README\.md#|#|g' \
      -e 's|\.\./scaling_aws/README\.md|#design-a-system-that-scales-to-millions-of-users-on-aws|g' \
      "$dir/README.md" >> "$tmpfile"
  done
  printf '\n' >> "$tmpfile"

  generate_from_stdin 'README.epub' 'en' < "$tmpfile"
)

generate() {
  local name="$1"
  local language="$2"

  generate_from_stdin "$name.epub" "$language" < "$name.md"
}

# Check if dependencies exist and meet minimum version requirements
check_dependencies() {
  local i=0
  for dependency in "${dependencies[@]}"; do
    if ! command -v "$dependency" >/dev/null 2>&1; then
      echo "Error: $dependency is not installed." >&2
      exit 1
    else
      local requiredver="${dependencies_minimum_version[i]}"
      local currentver
      currentver="$("$dependency" --version | awk 'NR==1 {val=$2} END {print val}')"
      if [ "$(printf '%s\n' "$requiredver" "$currentver" | sort -V | awk 'NR==1 {val=$0} END {print val}')" != "$requiredver" ]; then
        echo "Error: $dependency version must be >= ${requiredver} (found ${currentver})." >&2
        exit 1
      fi
    fi
    i=$((i + 1))
  done
}

dependencies=("pandoc")
dependencies_minimum_version=("2.3")

check_dependencies
generate_with_solutions
generate README-ja ja
generate README-zh-Hans zh-Hans
generate README-zh-TW zh-TW
