# Implementation Notes
- Fixed case-insensitive city normalization and city aliases.
- Corrected experience parsing to return the minimum required years.
- Fixed duplicate detection by normalizing case and removing URL query parameters.
- Implemented search with city, role and fresher eligibility filters.
- Added a FastAPI GET /jobs endpoint with newest-first sorting.
- Resolved Python interpreter and module import issues during development.
- Preserved the original tests and added eight search tests; all 11 passed.
- Chose the backend track and did not implement a frontend.
- Limitation: URL normalization removes all query parameters, not only tracking parameters.