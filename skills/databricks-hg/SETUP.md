# Databricks Setup Guide for Mac

Complete setup guide for accessing the HG Insights Databricks Revenue Operations data warehouse on macOS.

## Prerequisites

- macOS (tested on macOS Sonoma 14.6+)
- Homebrew package manager
- Access to HG Insights Databricks workspace

## Step 1: Install Databricks CLI

The Databricks CLI allows you to interact with Databricks from your terminal.

### Install via Homebrew

```bash
# Add Databricks tap
brew tap databricks/tap

# Install Databricks CLI
brew install databricks
```

### Verify Installation

```bash
# Check version
databricks --version
```

You should see output like: `Version v0.276.0` or similar.

## Step 2: Authenticate with Databricks

### Browser-Based OAuth 

This is the easiest method and works well for most users.

```bash
databricks auth login --host https://hginsights-rev-ops-prod.cloud.databricks.com
```

**What happens:**
1. A browser window will open
2. You'll be prompted to log in with your HG Insights credentials
3. After successful login, the CLI will be authenticated

**Important:** When prompted for "Databricks profile name", enter your HG email address (e.g., `jane.doe@hginsights.com`). This makes it easy to identify your profile later.


### Verify Authentication

```bash
databricks current-user me
```

**Expected output:**
```json
{
  "active": true,
  "displayName": "Your Name",
  "emails": [
    {
      "primary": true,
      "type": "work",
      "value": "your.name@hginsights.com"
    }
  ],
  ...
}
```

If you see your user information, authentication is successful!

## Step 3: Set Default Profile

To avoid typing `--profile yourname@hginsights.com` on every command, set a default profile in your shell configuration.

### For zsh (default on modern Macs)

```bash
# Open your zsh config
code ~/.zshrc

# Or use nano if you don't have VS Code
nano ~/.zshrc
```

Add this line at the end (replace with your email):

```bash
# Databricks default profile
export DATABRICKS_CONFIG_PROFILE=your.name@hginsights.com
```

Save and reload your shell:

```bash
source ~/.zshrc
```

### For bash

```bash
# Open your bash config
code ~/.bash_profile

# Or use nano
nano ~/.bash_profile
```

Add the same export line, then:

```bash
source ~/.bash_profile
```

### Verify Default Profile

```bash
# This should work WITHOUT --profile flag
databricks current-user me
```

If you still see your user info, the default profile is set correctly!

## Step 4: Test Database Access

Now test that you can access the HG revenue operations data:

```bash
# List available catalogs
databricks catalogs list

# List schemas in rev_ops_prod
databricks schemas list rev_ops_prod

# List tables in gtm_core
databricks tables list rev_ops_prod gtm_core

# Get details on the account dimension table
databricks tables get rev_ops_prod.gtm_core.dim_account
```

**Expected output:**
You should see lists of catalogs, schemas, and tables without any permission errors.

## Step 5: Enable Tab Completion (Optional but Recommended)

Make working with Databricks CLI easier by enabling tab completion.

### For zsh

```bash
# Open your zsh config
code ~/.zshrc
```

Add these lines:

```bash
# Databricks CLI completions
fpath+=$(brew --prefix)/share/zsh/site-functions
autoload -Uz compinit && compinit
```

Save and reload:

```bash
source ~/.zshrc
```

Now you can press Tab to autocomplete Databricks commands!

### For bash

```bash
# Check for completion script
ls $(brew --prefix)/etc/bash_completion.d/databricks

# Add to your .bash_profile
echo "source $(brew --prefix)/etc/bash_completion.d/databricks" >> ~/.bash_profile

source ~/.bash_profile
```

## Verification Checklist

Run through this checklist to confirm everything is working:

- [ ] `databricks --version` shows version number
- [ ] `databricks current-user me` shows your user info (without `--profile` flag)
- [ ] `databricks catalogs list` shows available catalogs
- [ ] `databricks schemas list rev_ops_prod` shows schemas (gtm_raw, gtm_core, gtm_mart)
- [ ] `databricks tables list rev_ops_prod gtm_core` shows tables
- [ ] `echo $DATABRICKS_CONFIG_PROFILE` shows your email
- [ ] Tab completion works (type `databricks cat` and press Tab)

## Troubleshooting

### "Command not found: databricks"

The CLI wasn't installed correctly.

**Solution:**
```bash
# Reinstall
brew uninstall databricks
brew tap databricks/tap
brew install databricks
```

### "Error: default auth: cannot configure default credentials"

Your default profile isn't set or is incorrect.

**Solution:**
```bash
# Check if profile exists
cat ~/.databrickscfg

# Verify environment variable
echo $DATABRICKS_CONFIG_PROFILE

# Re-authenticate if needed
databricks auth login --host https://hginsights-rev-ops-prod.cloud.databricks.com
```

### Browser window doesn't open during OAuth

The OAuth flow failed to launch your browser.

**Solution:**
1. Copy the URL shown in the terminal
2. Paste it into your browser manually
3. Complete the authentication flow
4. Or use Option B (Personal Access Token) instead

### "Permission denied" when accessing tables

You don't have access to the Databricks workspace or specific catalogs.

**Solution:**
- Contact the data team (Elia Kemp) to request access
- Verify you're using your HG Insights email

### Tab completion doesn't work

Completion scripts aren't loaded properly.

**Solution:**
```bash
# For zsh, make sure these lines are in ~/.zshrc:
fpath+=$(brew --prefix)/share/zsh/site-functions
autoload -Uz compinit && compinit

# Reload shell
source ~/.zshrc

# Start a new terminal window
```

### Changes to ~/.zshrc don't take effect

You need to reload your shell configuration.

**Solution:**
```bash
# Reload zsh config
source ~/.zshrc

# Or open a new terminal window
```

## What You've Configured

After completing this setup:

1. ✅ Databricks CLI installed and accessible from terminal
2. ✅ Authenticated to HG Insights Databricks workspace
3. ✅ Profile saved in `~/.databrickscfg`
4. ✅ Default profile set via `DATABRICKS_CONFIG_PROFILE` environment variable
5. ✅ Tab completion enabled for easier command entry
6. ✅ Access to `rev_ops_prod` catalog with sales, pipeline, and GTM data

## Next Steps

Now that setup is complete:

1. **Explore the data**: See [QUERY_EXAMPLES.md](QUERY_EXAMPLES.md) for query patterns
2. **Use Claude Code**: Ask Claude to analyze Databricks data - the skill will handle it automatically
3. **Web UI**: Visit https://hginsights-rev-ops-prod.cloud.databricks.com to explore via browser

## Getting Help

- **Setup issues**: See [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
- **Data access**: Contact Elia Kemp (data team)
- **CLI documentation**: https://docs.databricks.com/en/dev-tools/cli/index.html
