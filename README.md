[![Build status](https://dev.azure.com/infinityinnovators/Online%20Assessment%20Tool/_apis/build/status/User%20Management/User%20Management%20API)](https://dev.azure.com/infinityinnovators/Online%20Assessment%20Tool/_build/latest?definitionId=5)

# Introduction

Common API that is called OAT API is linked with OAT Web

# Getting Started

1. Clone the repo.
2. Install [Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/install/download.html) as the Python package and environment manager.
3. Import conda environment from file.

`conda env create -f oat-env.yaml`

# Environment Setup

### Development

- Set the postgresql database credentials in [configs.properties](https://dev.azure.com/infinityinnovators/Online%20Assessment%20Tool/_git/User%20Management?path=%2Fsrc%2Futils%2Fconfigs.properties&version=GBOAT-63&line=1&lineEnd=1&lineStartColumn=2&lineEndColumn=5&lineStyle=plain).
- Set Azure AD credentials in [configs.properties](https://dev.azure.com/infinityinnovators/Online%20Assessment%20Tool/_git/User%20Management?path=%2Fsrc%2Futils%2Fconfigs.properties&version=GBOAT-63&line=1&lineEnd=1&lineStartColumn=2&lineEndColumn=5&lineStyle=plain).

  `export FLASK_ENV=development`

### Production

- Set all [configs.properties](https://dev.azure.com/infinityinnovators/Online%20Assessment%20Tool/_git/User%20Management?path=%2Fsrc%2Futils%2Fconfigs.properties&version=GBOAT-63&line=1&lineEnd=1&lineStartColumn=2&lineEndColumn=5&lineStyle=plain) as OS system variables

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

4. Refer [API Documentation](https://infinityinnovators.atlassian.net/browse/OAT-44?atlOrigin=eyJpIjoiYTk1YzQ3OTJlZTZlNGJmZWE5YTQ3NmMxYjNkMTEzNjYiLCJwIjoiaiJ9) for endpoints.
