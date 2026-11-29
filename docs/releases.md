# Releases and revisions

Project versions (v0.1, v0.2, …) identify repository snapshots. Board revisions (for example detector-head rev A) identify physical designs. A documentation release can advance without a board revision.

1. Update the changelog and write release notes under releases/ with the exact tag as filename. Describe the design status, board revisions, test evidence and available files.
2. Set VERSION to the tag. A push to main changing VERSION invokes the release workflow. It publishes the notes for that commit and creates the tag. Use a fresh version for each release.
3. For a hardware release, attach the checked manufacturing archives, PDF drawings and checksum list. Link artifacts to the board revisions they represent.

v0.1 is the repository and design baseline. Board revisions are unassigned.
