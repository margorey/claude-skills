#!/usr/bin/env python3
"""
Fetch Jira issue details (title, description, and comments) from a Jira URL.

Usage:
    python fetch_jira_issue.py <jira_url>

Example:
    python fetch_jira_issue.py https://hgdata.atlassian.net/browse/MITB-74

Requires environment variables:
    JIRA_EMAIL: Your Atlassian account email
    JIRA_API_TOKEN: Your Atlassian API token (create at https://id.atlassian.com/manage-profile/security/api-tokens)
"""

import os
import re
import sys
from typing import Dict, List, Optional
import requests
from requests.auth import HTTPBasicAuth
import json


def extract_issue_key_and_domain(jira_url: str) -> tuple[str, str]:
    """
    Extract the issue key and Jira domain from a Jira URL.

    Args:
        jira_url: Full Jira URL (e.g., https://hgdata.atlassian.net/browse/MITB-74)

    Returns:
        Tuple of (issue_key, jira_domain)

    Raises:
        ValueError: If URL format is invalid
    """
    # Match pattern: https://{domain}.atlassian.net/browse/{ISSUE-KEY}
    pattern = r'https?://([^/]+\.atlassian\.net)/browse/([A-Z]+-\d+)'
    match = re.match(pattern, jira_url)

    if not match:
        raise ValueError(
            f"Invalid Jira URL format: {jira_url}\n"
            f"Expected format: https://domain.atlassian.net/browse/ISSUE-KEY"
        )

    jira_domain = match.group(1)
    issue_key = match.group(2)

    return issue_key, jira_domain


def get_jira_issue(
    issue_key: str,
    jira_domain: str,
    email: str,
    api_token: str
) -> Dict:
    """
    Fetch issue details from Jira API.

    Args:
        issue_key: Jira issue key (e.g., MITB-74)
        jira_domain: Jira domain (e.g., hgdata.atlassian.net)
        email: Atlassian account email
        api_token: Atlassian API token

    Returns:
        Dict containing issue data

    Raises:
        requests.exceptions.RequestException: If API request fails
    """
    url = f"https://{jira_domain}/rest/api/3/issue/{issue_key}"

    # Request specific fields to optimize response
    params = {
        "fields": "summary,description,comment,status,assignee,reporter,created,updated,priority"
    }

    auth = HTTPBasicAuth(email, api_token)

    response = requests.get(url, auth=auth, params=params)
    response.raise_for_status()

    return response.json()


def format_issue_output(issue_data: Dict) -> str:
    """
    Format issue data into a readable markdown output.

    Args:
        issue_data: Raw issue data from Jira API

    Returns:
        Formatted markdown string
    """
    fields = issue_data.get("fields", {})

    # Extract basic info
    issue_key = issue_data.get("key", "Unknown")
    summary = fields.get("summary", "No summary")
    description = fields.get("description", {})
    status = fields.get("status", {}).get("name", "Unknown")

    # Extract assignee
    assignee = fields.get("assignee")
    assignee_name = assignee.get("displayName", "Unassigned") if assignee else "Unassigned"

    # Extract reporter
    reporter = fields.get("reporter")
    reporter_name = reporter.get("displayName", "Unknown") if reporter else "Unknown"

    # Extract dates
    created = fields.get("created", "Unknown")
    updated = fields.get("updated", "Unknown")

    # Extract priority
    priority = fields.get("priority")
    priority_name = priority.get("name", "None") if priority else "None"

    # Process description (Atlassian Document Format)
    description_text = extract_text_from_adf(description) if description else "No description"

    # Extract comments
    comments = fields.get("comment", {}).get("comments", [])

    # Build output
    output = []
    output.append(f"# {issue_key}: {summary}")
    output.append("")
    output.append(f"**Status:** {status}")
    output.append(f"**Priority:** {priority_name}")
    output.append(f"**Assignee:** {assignee_name}")
    output.append(f"**Reporter:** {reporter_name}")
    output.append(f"**Created:** {created}")
    output.append(f"**Updated:** {updated}")
    output.append("")
    output.append("## Description")
    output.append("")
    output.append(description_text)
    output.append("")

    # Add comments
    if comments:
        output.append(f"## Comments ({len(comments)})")
        output.append("")

        for i, comment in enumerate(comments, 1):
            author = comment.get("author", {}).get("displayName", "Unknown")
            created = comment.get("created", "Unknown")
            body = comment.get("body", {})
            comment_text = extract_text_from_adf(body) if body else "No content"

            output.append(f"### Comment {i} - {author}")
            output.append(f"*Posted: {created}*")
            output.append("")
            output.append(comment_text)
            output.append("")
            output.append("---")
            output.append("")
    else:
        output.append("## Comments")
        output.append("")
        output.append("*No comments yet*")
        output.append("")

    return "\n".join(output)


def extract_text_from_adf(adf_content: Dict) -> str:
    """
    Extract plain text from Atlassian Document Format (ADF).

    Args:
        adf_content: ADF formatted content

    Returns:
        Plain text string
    """
    if not adf_content or not isinstance(adf_content, dict):
        return ""

    def process_node(node: Dict) -> str:
        if not isinstance(node, dict):
            return ""

        node_type = node.get("type", "")
        content = node.get("content", [])
        text = node.get("text", "")

        # Handle text nodes
        if node_type == "text":
            return text

        # Handle paragraphs
        if node_type == "paragraph":
            parts = [process_node(child) for child in content]
            return "".join(parts) + "\n\n"

        # Handle headings
        if node_type == "heading":
            level = node.get("attrs", {}).get("level", 1)
            parts = [process_node(child) for child in content]
            heading_text = "".join(parts)
            return f"{'#' * level} {heading_text}\n\n"

        # Handle lists
        if node_type in ["bulletList", "orderedList"]:
            items = []
            for child in content:
                item_text = process_node(child).strip()
                prefix = "- " if node_type == "bulletList" else "1. "
                items.append(f"{prefix}{item_text}")
            return "\n".join(items) + "\n\n"

        if node_type == "listItem":
            parts = [process_node(child) for child in content]
            return "".join(parts).strip()

        # Handle code blocks
        if node_type == "codeBlock":
            language = node.get("attrs", {}).get("language", "")
            parts = [process_node(child) for child in content]
            code = "".join(parts)
            return f"```{language}\n{code}\n```\n\n"

        # Handle blockquotes
        if node_type == "blockquote":
            parts = [process_node(child) for child in content]
            quoted = "".join(parts)
            lines = quoted.strip().split("\n")
            return "\n".join(f"> {line}" for line in lines) + "\n\n"

        # Handle other nodes with content
        if content:
            parts = [process_node(child) for child in content]
            return "".join(parts)

        return ""

    result = process_node(adf_content)
    return result.strip()


def main():
    """Main entry point."""
    if len(sys.argv) != 2:
        print("Usage: python fetch_jira_issue.py <jira_url>")
        print("Example: python fetch_jira_issue.py https://hgdata.atlassian.net/browse/MITB-74")
        sys.exit(1)

    jira_url = sys.argv[1]

    # Get credentials from environment
    email = os.getenv("JIRA_EMAIL")
    api_token = os.getenv("JIRA_API_TOKEN")

    if not email or not api_token:
        print("Error: Missing required environment variables")
        print("Please set JIRA_EMAIL and JIRA_API_TOKEN")
        print("")
        print("Create an API token at: https://id.atlassian.com/manage-profile/security/api-tokens")
        sys.exit(1)

    try:
        # Extract issue key and domain
        issue_key, jira_domain = extract_issue_key_and_domain(jira_url)

        print(f"Fetching issue {issue_key} from {jira_domain}...")
        print("")

        # Fetch issue data
        issue_data = get_jira_issue(issue_key, jira_domain, email, api_token)

        # Format and print output
        output = format_issue_output(issue_data)
        print(output)

    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except requests.exceptions.HTTPError as e:
        print(f"HTTP Error: {e}")
        print(f"Response: {e.response.text}")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
