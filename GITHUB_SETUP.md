# GITHUB_SETUP.md

## Setting Up Twitter API Secrets

1. **Create a Twitter Developer Account**: Visit the [Twitter Developer Portal](https://developer.twitter.com/) and log in with your Twitter account.
2. **Create a New App**: Once logged in, navigate to "Projects & Apps" and create a new app. Fill in the required details.
3. **Generate API Keys and Tokens**: After creating the app, you will have access to your API Key, API Secret Key, Access Token, and Access Token Secret.  Make sure to copy these values.
4. **Save Secrets**: In your GitHub repository, navigate to "Settings" > "Secrets" > "Actions" and create new repository secrets for:
   - `TWITTER_API_KEY`
   - `TWITTER_API_SECRET_KEY`
   - `TWITTER_ACCESS_TOKEN`
   - `TWITTER_ACCESS_TOKEN_SECRET`

## Configuring GitHub Actions

1. **Create a GitHub Action Workflow**: In your repository, create a directory named `.github/workflows`, and inside, create a new YAML file, e.g., `twitter_workflow.yml`.
2. **Define Your Workflow**: Add the following configuration to your YAML file:
   ```yaml
   name: Twitter API Workflow
   on:
     push:
       branches:
         - main
   jobs:
     build:
       runs-on: ubuntu-latest
       steps:
       - name: Checkout code
         uses: actions/checkout@v2
       - name: Run Twitter Bot
         env:
           TWITTER_API_KEY: ${{ secrets.TWITTER_API_KEY }}
           TWITTER_API_SECRET_KEY: ${{ secrets.TWITTER_API_SECRET_KEY }}
           TWITTER_ACCESS_TOKEN: ${{ secrets.TWITTER_ACCESS_TOKEN }}
           TWITTER_ACCESS_TOKEN_SECRET: ${{ secrets.TWITTER_ACCESS_TOKEN_SECRET }}
         run: |
           # Your script to interact with Twitter API goes here
           echo "Running Twitter bot..."
   ```
3. **Commit Your Changes**: Save the YAML file and commit your changes to the repository.

4. **Trigger the Workflow**: The workflow will automatically run on every push to the main branch, utilizing the saved Twitter API secrets.