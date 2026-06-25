import base64
import html
import mimetypes
import smtplib
from datetime import time
from email.message import EmailMessage
from pathlib import Path

from pydantic import BaseModel, Field, HttpUrl

SMTP_HOST = "127.0.0.1"
SMTP_PORT = 1025

FROM_EMAIL = "newsletter@example.com"
TO_EMAIL = "test@example.com"
STATIC_DIR = Path(__file__).parent / "static"

DISCLAIMER = (
    "You are receiving this newsletter because you are part of the builder "
    "community. Content is curated for informational purposes and may change "
    "throughout the day."
)


class Article(BaseModel):
    title: str
    description: str
    author: str
    link: HttpUrl


class AgendaItem(BaseModel):
    name: str
    start_time: time


class UsefulLink(BaseModel):
    title: str
    link: HttpUrl


class AppPromotion(BaseModel):
    title: str
    description: str
    link: HttpUrl
    logo: str = Field(description="Logo filename located in the static directory")


class NewsletterIssue(BaseModel):
    title: str
    headline: str
    intro: str
    articles: list[Article] = Field(default_factory=list)
    agenda: list[AgendaItem] = Field(default_factory=list)
    links: list[UsefulLink] = Field(default_factory=list)
    app_promotion: AppPromotion | None = None
    mattermost_url: HttpUrl


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def url(value: HttpUrl) -> str:
    return esc(str(value))


def format_time(value: time) -> str:
    return value.strftime("%H:%M")


def logo_data_uri(logo_filename: str) -> str:
    logo_path = (STATIC_DIR / logo_filename).resolve()
    static_dir = STATIC_DIR.resolve()
    if static_dir not in logo_path.parents and logo_path != static_dir:
        raise ValueError("App promotion logo must be inside the static directory")

    media_type, _ = mimetypes.guess_type(logo_path)
    if media_type is None:
        media_type = "application/octet-stream"

    encoded_logo = base64.b64encode(logo_path.read_bytes()).decode("ascii")
    return f"data:{media_type};base64,{encoded_logo}"


def render_articles(issue: NewsletterIssue) -> str:
    if not issue.articles:
        return ""

    cards = []
    for article in issue.articles:
        cards.append(
            f"""
            <tr>
              <td style="padding:0 0 16px;">
                <table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="background:#ffffff;border:1px solid #dfe6df;border-radius:24px;">
                  <tr>
                    <td style="padding:24px;">
                      <h3 style="margin:0 0 10px;font-size:20px;line-height:1.3;font-weight:800;color:#0e1f17;">
                        <a href="{url(article.link)}" style="color:#0e1f17;text-decoration:none;">{esc(article.title)}</a>
                      </h3>
                      <p style="margin:0 0 14px;font-size:15px;line-height:1.6;color:#52605a;">{esc(article.description)}</p>
                      <p style="margin:0 0 18px;font-size:13px;line-height:1.5;color:#52605a;">By {esc(article.author)}</p>
                      <a href="{url(article.link)}" style="color:#163300;font-size:14px;font-weight:800;text-decoration:none;">Read article →</a>
                    </td>
                  </tr>
                </table>
              </td>
            </tr>
            """
        )

    return f"""
    <tr>
      <td style="padding:34px 0;border-top:1px solid #dfe6df;">
        <h2 style="margin:0 0 12px;font-size:34px;line-height:1;font-weight:800;letter-spacing:-0.04em;color:#0e1f17;">Featured articles</h2>
        <p style="margin:0 0 24px;font-size:16px;line-height:1.6;color:#52605a;">Useful reads selected to help you build with more clarity today.</p>
        <table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0">
          {''.join(cards)}
        </table>
      </td>
    </tr>
    """


def render_agenda(issue: NewsletterIssue) -> str:
    if issue.agenda:
        rows = []
        for item in sorted(issue.agenda, key=lambda agenda_item: agenda_item.start_time):
            rows.append(
                f"""
                <tr>
                  <td valign="top" width="82" style="padding:0 16px 16px 0;font-size:14px;font-weight:800;color:#163300;white-space:nowrap;">{format_time(item.start_time)}</td>
                  <td valign="top" style="padding:0 0 16px;border-left:3px solid #9fe870;">
                    <div style="margin-left:18px;background:#ffffff;border:1px solid #dfe6df;border-radius:16px;padding:14px 16px;font-size:15px;line-height:1.5;font-weight:700;color:#0e1f17;">{esc(item.name)}</div>
                  </td>
                </tr>
                """
            )
        body = f"""
        <table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0">
          {''.join(rows)}
        </table>
        """
    else:
        body = """
        <table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="background:#f6f8f5;border:1px solid #dfe6df;border-radius:20px;">
          <tr>
            <td style="padding:22px;font-size:15px;line-height:1.6;color:#52605a;">No scheduled activities today. Use the extra space to build.</td>
          </tr>
        </table>
        """

    return f"""
    <tr>
      <td style="padding:34px 0;border-top:1px solid #dfe6df;">
        <h2 style="margin:0 0 12px;font-size:34px;line-height:1;font-weight:800;letter-spacing:-0.04em;color:#0e1f17;">Today's agenda</h2>
        <p style="margin:0 0 24px;font-size:16px;line-height:1.6;color:#52605a;">A quick timeline of what is happening today.</p>
        {body}
      </td>
    </tr>
    """


def render_links(issue: NewsletterIssue) -> str:
    if not issue.links:
        return ""

    rows = []
    for link in issue.links:
        rows.append(
            f"""
            <tr>
              <td style="padding:0 0 10px;">
                <a href="{url(link.link)}" style="display:block;background:#ffffff;border:1px solid #dfe6df;border-radius:16px;padding:14px 16px;color:#163300;font-size:15px;font-weight:800;text-decoration:none;">{esc(link.title)} →</a>
              </td>
            </tr>
            """
        )

    return f"""
    <tr>
      <td style="padding:34px 0;border-top:1px solid #dfe6df;">
        <h2 style="margin:0 0 12px;font-size:34px;line-height:1;font-weight:800;letter-spacing:-0.04em;color:#0e1f17;">Useful links</h2>
        <p style="margin:0 0 24px;font-size:16px;line-height:1.6;color:#52605a;">Fast entry points for the places builders need most.</p>
        <table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0">
          {''.join(rows)}
        </table>
      </td>
    </tr>
    """


def render_app_promotion(issue: NewsletterIssue) -> str:
    if issue.app_promotion is None:
        return ""

    promotion = issue.app_promotion
    return f"""
    <tr>
      <td style="padding:34px 0;border-top:1px solid #dfe6df;">
        <table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="background:#163300;border-radius:28px;">
          <tr>
            <td style="padding:28px;">
              <table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0">
                <tr>
                  <td valign="top" width="88" style="padding:0 22px 0 0;">
                    <img src="{esc(logo_data_uri(promotion.logo))}" width="72" height="72" alt="{esc(promotion.title)} logo" style="display:block;width:72px;height:72px;border-radius:18px;background:#ffffff;object-fit:cover;">
                  </td>
                  <td valign="top">
                    <p style="margin:0 0 8px;font-size:12px;font-weight:800;letter-spacing:0.18em;text-transform:uppercase;color:#9fe870;">App promotion</p>
                    <h2 style="margin:0 0 10px;font-size:28px;line-height:1.1;font-weight:800;letter-spacing:-0.035em;color:#ffffff;">{esc(promotion.title)}</h2>
                    <p style="margin:0 0 20px;font-size:16px;line-height:1.6;color:#dfe6df;">{esc(promotion.description)}</p>
                    <a href="{url(promotion.link)}" style="display:inline-block;background:#9fe870;color:#163300;text-decoration:none;padding:13px 20px;border-radius:999px;font-size:15px;font-weight:800;">Try the app →</a>
                  </td>
                </tr>
              </table>
            </td>
          </tr>
        </table>
      </td>
    </tr>
    """


def render_html(issue: NewsletterIssue) -> str:
    return f"""
<!doctype html>
<html lang="en">
  <body style="margin:0;padding:0;background:#ffffff;font-family:Inter,system-ui,-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;color:#0e1f17;">
    <div style="display:none;max-height:0;overflow:hidden;color:transparent;">{esc(issue.headline)}</div>
    <table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="background:#ffffff;margin:0;padding:0;">
      <tr>
        <td align="center" style="padding:0 16px;">
          <table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="max-width:720px;margin:0 auto;">
            <tr>
              <td style="height:72px;border-bottom:1px solid #dfe6df;font-size:18px;font-weight:800;letter-spacing:-0.03em;color:#0e1f17;">{esc(issue.title)}</td>
            </tr>
            <tr>
              <td style="padding:54px 0 42px;">
                <p style="margin:0 0 16px;font-size:12px;font-weight:800;letter-spacing:0.22em;text-transform:uppercase;color:#163300;">Daily builder brief</p>
                <h1 style="margin:0;max-width:650px;font-size:48px;line-height:1.02;font-weight:800;letter-spacing:-0.05em;color:#0e1f17;">{esc(issue.headline)}</h1>
                <p style="margin:22px 0 0;max-width:600px;font-size:17px;line-height:1.65;color:#52605a;">{esc(issue.intro)}</p>
              </td>
            </tr>
            {render_articles(issue)}
            {render_agenda(issue)}
            {render_links(issue)}
            {render_app_promotion(issue)}
            <tr>
              <td style="padding:34px 0 56px;border-top:1px solid #dfe6df;">
                <table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="background:#f6f8f5;border:1px solid #dfe6df;border-radius:24px;">
                  <tr>
                    <td style="padding:28px;">
                      <h2 style="margin:0 0 12px;font-size:28px;line-height:1.1;font-weight:800;letter-spacing:-0.035em;color:#0e1f17;">Build with the community</h2>
                      <p style="margin:0 0 22px;font-size:16px;line-height:1.6;color:#52605a;">Ask questions, share progress, and find today's conversation in Mattermost.</p>
                      <a href="{url(issue.mattermost_url)}" style="display:inline-block;background:#9fe870;color:#163300;text-decoration:none;padding:14px 22px;border-radius:999px;font-size:15px;font-weight:800;">Connect on Mattermost</a>
                    </td>
                  </tr>
                </table>
                <p style="margin:28px 0 0;font-size:13px;line-height:1.6;color:#52605a;">{DISCLAIMER}</p>
              </td>
            </tr>
          </table>
        </td>
      </tr>
    </table>
  </body>
</html>
"""


def render_text(issue: NewsletterIssue) -> str:
    lines = [issue.title, "", issue.headline, "", issue.intro, ""]

    if issue.articles:
        lines.append("Featured articles")
        for article in issue.articles:
            lines.extend([
                f"- {article.title} by {article.author}",
                f"  {article.description}",
                f"  {article.link}",
            ])
        lines.append("")

    lines.append("Today's agenda")
    if issue.agenda:
        for item in sorted(issue.agenda, key=lambda agenda_item: agenda_item.start_time):
            lines.append(f"- {format_time(item.start_time)} {item.name}")
    else:
        lines.append("No scheduled activities today. Use the extra space to build.")
    lines.append("")

    if issue.links:
        lines.append("Useful links")
        for useful_link in issue.links:
            lines.append(f"- {useful_link.title}: {useful_link.link}")
        lines.append("")

    if issue.app_promotion:
        lines.append("App promotion")
        lines.extend([
            f"- {issue.app_promotion.title}",
            f"  {issue.app_promotion.description}",
            f"  {issue.app_promotion.link}",
        ])
        lines.append("")

    lines.extend([f"Connect on Mattermost: {issue.mattermost_url}", "", DISCLAIMER])
    return "\n".join(str(line) for line in lines)


def build_sample_issue() -> NewsletterIssue:
    return NewsletterIssue(
        title="Daily Builder Brief",
        headline="Ideas, events, and links to help you build better today.",
        intro="A curated daily digest for builders: practical articles, today's agenda, and the links you need to keep moving.",
        articles=[
            Article(
                title="Make decisions smaller",
                description="A practical guide to reducing uncertainty by turning big product choices into focused experiments.",
                author="Maya Chen",
                link="https://example.com/articles/smaller-decisions",
            ),
            Article(
                title="The builder's morning checklist",
                description="Five questions that help teams align, unblock, and ship meaningful progress before lunch.",
                author="Sam Rivera",
                link="https://example.com/articles/morning-checklist",
            ),
        ],
        agenda=[
            AgendaItem(name="Morning standup", start_time=time(9, 30)),
            AgendaItem(name="Product review", start_time=time(11, 0)),
            AgendaItem(name="Demo session", start_time=time(15, 0)),
        ],
        links=[
            UsefulLink(title="Open the builder hub", link="https://example.com/hub"),
            UsefulLink(title="Read the project handbook", link="https://example.com/handbook"),
            UsefulLink(title="Submit a demo", link="https://example.com/demo"),
        ],
        app_promotion=AppPromotion(
            title="Builder Companion",
            description="Capture ideas, plan experiments, and share progress with your team from one lightweight workspace.",
            link="https://example.com/apps/builder-companion",
            logo="builder-companion.svg",
        ),
        mattermost_url="https://mattermost.example.com",
    )


def send_issue(issue: NewsletterIssue) -> None:
    msg = EmailMessage()
    msg["Subject"] = issue.title
    msg["From"] = FROM_EMAIL
    msg["To"] = TO_EMAIL
    msg.set_content(render_text(issue))
    msg.add_alternative(render_html(issue), subtype="html")

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as smtp:
        smtp.send_message(msg)


if __name__ == "__main__":
    send_issue(build_sample_issue())
    print("Email sent successfully.")
