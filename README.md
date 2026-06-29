# Email Automation

A simple, lightweight, and customizable Python script to send automated HTML emails to a list of recipients using SMTP. It supports dynamic email subjects and HTML bodies using placeholders, and includes built-in rate limiting to prevent being blocked by email providers.

## Features

- **Dynamic HTML Templates:** Use `{placeholder}` syntax in your HTML body to personalize emails for each recipient.
- **Dynamic Subjects:** Define the subject directly within the HTML template file using a special comment tag.
- **CSV Support:** Easily load your recipient list and custom variables from a CSV file.
- **Rate Limiting:** Built-in delay between sending emails to avoid spam filters and respect provider limits.
- **SSL/TLS Support:** Secure connection to your SMTP server.

## Prerequisites

- Python 3.6 or higher.
- An email account with SMTP access. (For Gmail, you will need to create an **App Password** as standard passwords will not work).

## Setup

1. **Clone or download the repository** to your local machine.

2. **Configure SMTP Settings:**
   Open `config.json` and fill in your email credentials and preferences:
   ```json
   {
     "smtp_host": "smtp.gmail.com",
     "smtp_port": 465,
     "smtp_user": "your_email@gmail.com",
     "smtp_password": "your_app_password",
     "from_name": "Your Name",
     "use_ssl": true,
     "rate_limit_seconds": 1
   }
   ```
   *Note: If you're using Gmail, do not use your regular account password. Generate an [App Password](https://support.google.com/accounts/answer/185833?hl=en) in your Google Account security settings.*

## Usage

1. **Prepare Recipients:**
   Edit the `recipients.csv` file. The first row must be the header containing your variable names. At a minimum, you must have an `email` column.
   ```csv
   email,full_name
   john.doe@example.com,John Doe
   jane.smith@example.com,Jane Smith
   ```

2. **Customize your Template:**
   Edit `template.html`. 
   - Define the email subject using the special comment `<!-- SUBJECT: Your Subject Here -->` at the very top of the file.
   - Use `{variable_name}` inside the subject or the HTML body to inject data from your CSV columns (e.g., `{full_name}`).
   ```html
   <!-- SUBJECT: Welcome to our platform, {full_name}! -->
   <!DOCTYPE html>
   <html>
     <body>
       <h2>Hello {full_name},</h2>
       <p>We are glad to have you here.</p>
     </body>
   </html>
   ```

3. **Run the Script:**
   Execute `main.py` from your terminal or command prompt:
   ```bash
   python main.py
   ```
   The script will print out success (`✅`) or failure (`❌`) messages for each recipient in the console.

## File Structure

- `main.py`: The core python script that handles reading files and sending emails.
- `config.json`: Configuration file for SMTP server details and rate limits.
- `recipients.csv`: The list of contacts and personalized data variables.
- `template.html`: The HTML layout for the email, including the dynamic subject tag.

## Important Notes

- **Spam Filters:** Sending too many identical emails quickly might trigger spam filters. Use the `rate_limit_seconds` in `config.json` to introduce a pause between emails.
- **Provider Limits:** Be aware of your email provider's daily sending limits (e.g., Gmail typically limits accounts to 500 emails per day).
