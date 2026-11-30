"""Sample tickets loaded into an empty database.

Columns: title, description, status, priority, assignee, created_at.
"""

SEED_TICKETS = [
    ("Login fails on Safari", "Users on Safari 17 get a blank page after submitting the login form.", "open", 3, "amina", "2026-01-05T09:12:00+00:00"),  # noqa: E501
    ("Export to CSV drops accented characters", "Names such as Hélène become H?l?ne in the exported file.", "in_progress", 2, "youssef", "2026-01-07T14:30:00+00:00"),  # noqa: E501
    ("Typo on the pricing page", "'Anual' instead of 'Annual' in the plan selector.", "closed", 1, "sara", "2026-01-08T10:05:00+00:00"),  # noqa: E501
    ("Password reset email arrives twice", "Every reset request sends two identical emails.", "open", 2, None, "2026-01-12T08:45:00+00:00"),  # noqa: E501
    ("Dashboard takes 12 seconds to load", "The ticket dashboard is slow for accounts with more than 500 tickets.", "in_progress", 3, "karim", "2026-01-15T16:20:00+00:00"),  # noqa: E501
    ("Add dark mode to settings page", "Requested by several users in the last survey.", "open", 1, None, "2026-01-19T11:00:00+00:00"),  # noqa: E501
    ("Session expires during checkout", "Users are logged out after 5 minutes on the payment page.", "closed", 3, "amina", "2026-01-22T13:40:00+00:00"),  # noqa: E501
    ("Search ignores ticket descriptions", "Searching for a word that appears only in a description returns nothing.", "open", 2, "youssef", "2026-01-26T09:30:00+00:00"),  # noqa: E501
    ("Mobile menu overlaps the logo", "On screens narrower than 360 pixels the menu covers the logo.", "in_progress", 1, "sara", "2026-02-02T15:10:00+00:00"),  # noqa: E501
    ("Payment webhook retries forever", "A failed webhook is retried without any limit.", "open", 3, "karim", "2026-02-04T07:55:00+00:00"),  # noqa: E501
    ("Invoice PDF shows wrong VAT rate", "Invoices for Belgian customers show 20% instead of 21%.", "open", 3, None, "2026-02-09T12:25:00+00:00"),  # noqa: E501
    ("Broken link in onboarding email", "The 'Get started' button points to a 404 page.", "closed", 1, "sara", "2026-02-11T10:00:00+00:00"),  # noqa: E501
    ("Allow assigning tickets to teams", "Tickets can only be assigned to one person today.", "open", 2, None, "2026-02-16T14:45:00+00:00"),  # noqa: E501
    ("Audit log misses permission changes", "Role changes made by administrators are not recorded.", "in_progress", 3, "amina", "2026-02-18T09:05:00+00:00"),  # noqa: E501
    ("Upgrade logging library", "The current version is no longer maintained.", "closed", 2, "karim", "2026-02-23T11:30:00+00:00"),  # noqa: E501
    ("Date picker shows US format for French users", "Dates appear as MM/DD/YYYY even with the French locale.", "open", 2, "youssef", "2026-03-02T08:20:00+00:00"),  # noqa: E501
    ("Slow query on ticket history", "Loading the history of an old ticket takes several seconds.", "in_progress", 2, "karim", "2026-03-04T16:00:00+00:00"),  # noqa: E501
    ("Attachments larger than 10 MB fail silently", "No error message is shown when the upload is rejected.", "open", 3, None, "2026-03-09T10:40:00+00:00"),  # noqa: E501
    ("[Imported] Customer portal timeout", "Imported from the previous tracker.", "open", 2, "amina", "2025-03-14T09:00:00+00:00"),  # noqa: E501
    ("[Imported] Legacy report generator crash", "Imported from the previous tracker.", "closed", 3, None, "2025-04-02T10:00:00+00:00"),  # noqa: E501
    ("[Imported] Notification emails in wrong language", "Imported from the previous tracker.", "open", 1, "sara", "2025-06-20T13:15:00+00:00"),  # noqa: E501
    ("[Imported] Rate limit too strict for partners", "Imported from the previous tracker.", "in_progress", 2, "youssef", "2025-08-11T08:30:00+00:00"),  # noqa: E501
    ("[Imported] Duplicate tickets after import", "Imported from the previous tracker.", "closed", 1, "karim", "2025-09-29T15:45:00+00:00"),  # noqa: E501
    ("[Imported] Login page not accessible with screen readers", "Imported from the previous tracker.", "open", 3, None, "2025-11-03T11:20:00+00:00"),  # noqa: E501
]
