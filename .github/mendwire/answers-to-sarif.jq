# Turns the answers of `mendwire triage --format json` into alerts for code
# scanning. "Not affected" gets none: the alert of the check itself stays anyway.
[.findings[]? | select(.answer != "not affected")] as $open
| {
    version: "2.1.0",
    "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
    runs: [{
      tool: {driver: {
        name: "Mendwire AI",
        informationUri: "https://github.com/yezz123/mendwire",
        rules: [$open | unique_by(.vulnerability)[] | {
          id: .vulnerability,
          shortDescription: {text: "\(.vulnerability) in \(.package)"},
          helpUri: "https://osv.dev/vulnerability/\(.vulnerability)",
          properties: {
            tags: ["security"],
            "security-severity": ({critical: "9.5", high: "8.0", medium: "5.5", low: "2.0"}[.priority] // "5.5")
          }
        }]
      }},
      results: [$open[] | ([.proof[]? | select(.file)][0] // {file: "uv.lock", line: 1}) as $place | {
        ruleId: .vulnerability,
        level: (if .answer == "affected" then "error" else "warning" end),
        message: {text: "The AI says \"\(.answer)\" for \(.package) \(.versions | join(", ")). \(.reason)"},
        locations: [{physicalLocation: {
          artifactLocation: {uri: $place.file},
          region: {startLine: ([$place.line, 1] | max)}
        }}]
      }]
    }]
  }
