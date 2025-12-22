

# Introduction

Common API that is called Inventory API is linked with Inventory Web

# Getting Started

1. Clone the repo.
2. Install [Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/install/download.html) as the Python package and environment manager.
3. Import conda environment from file.

`conda env create -f Inventory-env.yaml`

# Environment Setup

### Development

- Set the postgresql database credentials in [configs.properties](https://dev.azure.com/infinityinnovators/Online%20Assessment%20Tool/_git/User%20Management?path=%2Fsrc%2Futils%2Fconfigs.properties&version=GBInventory-63&line=1&lineEnd=1&lineStartColumn=2&lineEndColumn=5&lineStyle=plain).
- Set Azure AD credentials in [configs.properties](https://dev.azure.com/infinityinnovators/Online%20Assessment%20Tool/_git/User%20Management?path=%2Fsrc%2Futils%2Fconfigs.properties&version=GBInventory-63&line=1&lineEnd=1&lineStartColumn=2&lineEndColumn=5&lineStyle=plain).

  `export FLASK_ENV=development`

### Production

- Set all [configs.properties](https://dev.azure.com/infinityinnovators/Online%20Assessment%20Tool/_git/User%20Management?path=%2Fsrc%2Futils%2Fconfigs.properties&version=GBInventory-63&line=1&lineEnd=1&lineStartColumn=2&lineEndColumn=5&lineStyle=plain) as OS system variables

  `export FLASK_ENV=production`

# Build and Test

1. Build the schema with

   `python inventory.py db init`

   `python inventory.py db migrate`

   `python inventory.py db upgrade`

2. Seed the database with initial data

   `python inventory.py seed`

3. launch the server.

   `export FLASK_APP=run`

   `flask run`

4. Refer [API Documentation](https://infinityinnovators.atlassian.net/browse/Inventory-44?atlOrigin=eyJpIjoiYTk1YzQ3OTJlZTZlNGJmZWE5YTQ3NmMxYjNkMTEzNjYiLCJwIjoiaiJ9) for endpoints.
