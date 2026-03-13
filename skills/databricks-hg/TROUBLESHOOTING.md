# Databricks Troubleshooting Guide

Common issues and solutions when working with the HG Insights Databricks data warehouse.

## Authentication Issues

### "Error: default auth: cannot configure default credentials"

**Symptom:** Commands fail with authentication error even though you've logged in.

**Cause:** The `DATABRICKS_CONFIG_PROFILE` environment variable isn't set or doesn't match your profile name.

**Solution:**

1. Check if the environment variable is set:
   ```bash
   echo $DATABRICKS_CONFIG_PROFILE
   ```

2. If empty or incorrect, check your profile names:
   ```bash
   cat ~/.databrickscfg
   ```
   Look for `[your.name@hginsights.com]` sections

3. Set the correct profile in your shell config:
   ```bash
   # Add to ~/.zshrc
   export DATABRICKS_CONFIG_PROFILE=your.name@hginsights.com
   ```

4. Reload your shell:
   ```bash
   source ~/.zshrc
   ```

### "Profile not found" error

**Symptom:** CLI can't find your profile even though you've authenticated.

**Cause:** Profile name mismatch or corrupted config file.

**Solution:**

1. List all profiles:
   ```bash
   cat ~/.databrickscfg
   ```

2. Re-authenticate with the exact profile name:
   ```bash
   databricks auth login --host https://hginsights-rev-ops-prod.cloud.databricks.com
   ```
   When prompted, use your HG email as the profile name

3. Update your environment variable to match:
   ```bash
   export DATABRICKS_CONFIG_PROFILE=your.name@hginsights.com
   ```

### OAuth browser window doesn't open

**Symptom:** Running `databricks auth login` doesn't open a browser.

**Cause:** Terminal can't launch the default browser.

**Solution:**

**Option 1:** Copy the URL manually
1. Look for the URL in the terminal output
2. Copy and paste it into your browser
3. Complete the login flow

**Option 2:** Use a personal access token instead
1. Go to https://hginsights-rev-ops-prod.cloud.databricks.com
2. User Settings → Developer → Access tokens
3. Generate new token
4. Run `databricks configure --host https://hginsights-rev-ops-prod.cloud.databricks.com`
5. Paste your token when prompted

### Authentication expires

**Symptom:** Commands worked before but now fail with auth errors.

**Cause:** OAuth tokens can expire after a period of inactivity.

**Solution:**

Re-authenticate:
```bash
databricks auth login --host https://hginsights-rev-ops-prod.cloud.databricks.com
```

Use the same profile name as before to update the existing profile.

## Connection Issues

### "Connection refused" or timeout errors

**Symptom:** Can't connect to Databricks host.

**Possible causes:**
- Not connected to internet
- VPN required but not connected
- Databricks workspace is down

**Solution:**

1. Check internet connection
2. Check if VPN is required (ask IT team)
3. Try accessing the web UI: https://hginsights-rev-ops-prod.cloud.databricks.com
4. If web UI also fails, Databricks may be experiencing an outage

### SSL/TLS certificate errors

**Symptom:** Certificate verification errors.

**Cause:** Corporate proxy or network security settings.

**Solution:**

Contact IT team - this may require certificate installation or proxy configuration.

## Data Access Issues

### "Permission denied" when querying tables

**Symptom:** Can authenticate but can't access specific catalogs, schemas, or tables.

**Cause:** Your user doesn't have permissions for that resource.

**Solution:**

1. Verify you can access the catalog:
   ```bash
   databricks catalogs list
   ```
   You should see `rev_ops_prod` in the list

2. Try accessing a different schema:
   ```bash
   databricks schemas list rev_ops_prod
   ```

3. If you can't see expected resources, contact the data team (Elia Kemp) to request access

### "Table not found" error

**Symptom:** Query fails saying table doesn't exist.

**Cause:** Incorrect table name, schema name, or catalog name.

**Solution:**

1. Verify the table exists:
   ```bash
   # List tables in the schema
   databricks tables list rev_ops_prod gtm_core
   ```

2. Use the exact name from the list (names are case-sensitive)

3. Use full three-part names:
   ```bash
   # Correct
   databricks tables get rev_ops_prod.gtm_core.dim_account

   # Wrong (missing catalog)
   databricks tables get gtm_core.dim_account
   ```

### Slow query performance

**Symptom:** Queries take a very long time or timeout.

**Cause:** Large table scans, missing filters, or warehouse not running.

**Solution:**

1. Check if you're querying raw tables (these are very large)
2. Use mart or core tables instead - they're pre-aggregated
3. Add WHERE clauses to filter data
4. Contact data team if performance issues persist

## CLI Issues

### "Command not found: databricks"

**Symptom:** Terminal doesn't recognize `databricks` command.

**Cause:** Databricks CLI not installed or not in PATH.

**Solution:**

1. Install via Homebrew:
   ```bash
   brew tap databricks/tap
   brew install databricks
   ```

2. Verify installation:
   ```bash
   which databricks
   databricks --version
   ```

3. If still not found, restart your terminal

### Tab completion doesn't work

**Symptom:** Pressing Tab doesn't autocomplete commands.

**Cause:** Completion scripts not loaded.

**Solution for zsh:**

1. Add to `~/.zshrc`:
   ```bash
   fpath+=$(brew --prefix)/share/zsh/site-functions
   autoload -Uz compinit && compinit
   ```

2. Reload shell:
   ```bash
   source ~/.zshrc
   ```

3. Open a new terminal window

### Environment variable changes don't persist

**Symptom:** Setting `DATABRICKS_CONFIG_PROFILE` in terminal works, but it's gone after closing terminal.

**Cause:** Variable only set for current session, not saved to shell config.

**Solution:**

1. Add to shell config file (not just terminal):
   ```bash
   echo "export DATABRICKS_CONFIG_PROFILE=your.name@hginsights.com" >> ~/.zshrc
   ```

2. Reload:
   ```bash
   source ~/.zshrc
   ```

3. Verify it persists:
   ```bash
   # Close terminal and open a new one
   echo $DATABRICKS_CONFIG_PROFILE
   ```

## Output Formatting Issues

### JSON output is hard to read

**Symptom:** JSON responses are all on one line.

**Cause:** No JSON formatter installed.

**Solution:**

Use `jq` for pretty-printed JSON:

```bash
# Install jq
brew install jq

# Use with Databricks CLI
databricks tables get rev_ops_prod.gtm_core.dim_account -o json | jq
```

### Output is truncated

**Symptom:** Only seeing partial results.

**Cause:** Some commands have default result limits.

**Solution:**

Use `--max-results` flag:

```bash
databricks tables list rev_ops_prod gtm_raw --max-results 100
```

## Profile Management Issues

### Multiple profiles causing confusion

**Symptom:** Not sure which profile is being used.

**Cause:** Multiple profiles configured, unclear which is default.

**Solution:**

1. List all profiles:
   ```bash
   cat ~/.databrickscfg
   ```

2. Check which is default:
   ```bash
   echo $DATABRICKS_CONFIG_PROFILE
   ```

3. Test current profile:
   ```bash
   databricks current-user me
   ```

4. If wrong profile, update environment variable or use `--profile` flag:
   ```bash
   databricks current-user me --profile correct.name@hginsights.com
   ```

### Want to switch between profiles

**Symptom:** Need to use different profile temporarily.

**Solution:**

**Option 1:** Use `--profile` flag for single command:
```bash
databricks catalogs list --profile other.name@hginsights.com
```

**Option 2:** Change default profile:
```bash
export DATABRICKS_CONFIG_PROFILE=other.name@hginsights.com
```

**Option 3:** Update `~/.zshrc` for permanent change

## Specific Error Messages

### "unknown flag: --catalog-name"

**Symptom:** Trying to use a flag that doesn't exist.

**Cause:** Flag syntax changed in newer CLI versions or incorrect flag for that command.

**Solution:**

Check command help:
```bash
databricks schemas list --help
```

Correct syntax:
```bash
# Wrong
databricks schemas list --catalog-name rev_ops_prod

# Correct
databricks schemas list rev_ops_prod
```

### "accepts 2 arg(s), received 1"

**Symptom:** Command expects more arguments.

**Cause:** Missing required positional argument.

**Solution:**

Check command help:
```bash
databricks tables list --help
```

Provide all required arguments:
```bash
# Wrong (missing schema)
databricks tables list rev_ops_prod

# Correct (catalog and schema)
databricks tables list rev_ops_prod gtm_core
```

## Getting Additional Help

If you're still stuck:

1. **Check Databricks CLI docs**: https://docs.databricks.com/en/dev-tools/cli/index.html
2. **Contact data team**: Reach out to Elia Kemp for data access or schema questions
3. **Ask Claude**: If you have the databricks-hg skill installed, Claude can help troubleshoot
4. **Check Databricks status**: https://status.databricks.com

## Common Workflow Checks

### Pre-flight checklist before querying

Run these commands to verify everything is working:

```bash
# 1. Check auth
databricks current-user me

# 2. List catalogs
databricks catalogs list

# 3. List schemas
databricks schemas list rev_ops_prod

# 4. Test table access
databricks tables get rev_ops_prod.gtm_core.dim_account
```

If all four succeed, you're ready to query data!

### Reset authentication completely

If nothing else works, start fresh:

```bash
# 1. Remove existing config
rm ~/.databrickscfg

# 2. Re-authenticate
databricks auth login --host https://hginsights-rev-ops-prod.cloud.databricks.com

# 3. Set default profile in ~/.zshrc
export DATABRICKS_CONFIG_PROFILE=your.name@hginsights.com

# 4. Reload shell
source ~/.zshrc

# 5. Test
databricks current-user me
```
