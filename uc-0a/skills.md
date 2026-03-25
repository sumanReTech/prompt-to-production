# skills.md

skills:
  - name: classify_complaint
    description: Classify a single complaint based on its description into category, priority, reason, and flag.
    input: Dictionary containing a `description` field.
    output: Dictionary with `category`, `priority`, `reason`, and `flag` keys.
    error_handling: Output category `Other` and flag `NEEDS_REVIEW` if description is ambiguous or empty.

  - name: batch_classify
    description: Process an input CSV file and write results to an output CSV file.
    input: String file paths for `input` and `output`.
    output: None (IO operation results in a CSV file).
    error_handling: Handles missing files, null rows, and ensures the batch completes despite individual row failures.
