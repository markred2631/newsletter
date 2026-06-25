# Proposal: Daily Builder Newsletter

Author: TBD  
Status: Draft  
Type: Product Design  
Created: 2026-06-25

## Abstract

This proposal defines the structure and presentation of a daily email
newsletter that helps readers discover useful articles, understand the
agenda for the day, and access important links from one concise message.

The newsletter should feel polished, practical, and energizing. Its main
purpose is to help people build better by surfacing relevant knowledge,
upcoming activities, and community entry points in a format that is easy
to scan every morning.

## Motivation

Readers need a predictable daily touchpoint that answers three questions:

1. What should I read today?
2. What is happening today?
3. Where should I go next?

The current outline identifies the required content blocks, but it does
not specify hierarchy, data requirements, behavior when content is empty,
or visual treatment. This proposal turns the outline into an implementable
newsletter design.

## Goals

The newsletter shall:

- Make readers excited to open and read the email.
- Communicate that the newsletter exists to help people build better.
- Present articles, agenda items, and links in a consistent structure.
- Make the agenda visually scannable, preferably as a timeline or compact
  calendar-like sequence.
- Provide a clear community call to action via Mattermost.
- Include an unobtrusive but visible disclaimer in the footer.

## Non-Goals

This proposal does not define:

- The content sourcing or editorial workflow.
- Personalization rules.
- Email delivery infrastructure.
- Analytics or tracking requirements.

## Specification

### Overall Layout

The email shall be composed of the following sections, in order:

1. Header and hero
2. Featured articles
3. Today's agenda
4. Useful links
5. Footer

The layout should be optimized for email clients and mobile devices. On
narrow screens, all content should collapse to a single column.

### Header and Hero

The header shall include a newsletter title and a short headline. The copy
should be energetic but not exaggerated.

Suggested title:

> Daily Builder Brief

Suggested headline:

> Ideas, events, and links to help you build better today.

The hero should include one short paragraph explaining the value of the
newsletter. Example:

> A curated daily digest for builders: practical articles, today's agenda,
> and the links you need to keep moving.

### Featured Articles

The articles section shall list zero or more articles. Each article shall
include:

- Title
- Description
- Author
- Link

Recommended presentation:

- Use one card per article.
- Make the title the primary clickable element.
- Keep descriptions to one or two sentences.
- Show author metadata below the description.
- Include a small "Read article" affordance.

If there are no articles, the section should be omitted rather than shown
empty.

### Today's Agenda

The agenda section shall list activities scheduled for the current day.
Each activity shall include:

- Name
- Start time

Recommended presentation:

- Display agenda items as a vertical timeline.
- Put the start time in a fixed-width column.
- Put the activity name in a card or row beside the time.
- Use subtle separators so the sequence of activities is visually clear.

Example:

| Time | Activity |
| --- | --- |
| 09:30 | Morning standup |
| 11:00 | Product review |
| 15:00 | Demo session |

If there are no agenda items, show a short empty state such as:

> No scheduled activities today. Use the extra space to build.

### Useful Links

The links section shall list zero or more useful destinations. Each link
shall include:

- Title
- Link

Recommended presentation:

- Use a compact list or two-column grid.
- Keep labels action-oriented and easy to scan.
- Use consistent link styling across the email.

If there are no links, the section should be omitted.

### Footer

The footer shall include:

- A primary button linking to Mattermost.
- A short disclaimer.

Suggested Mattermost button label:

> Connect on Mattermost

Suggested disclaimer:

> You are receiving this newsletter because you are part of the builder
> community. Content is curated for informational purposes and may change
> throughout the day.

## Data Model

The implementation shall use Pydantic models to define, validate, and
serialize newsletter data. These models shall be the canonical contract
between content generation, rendering, and delivery code.

The minimum model set shall include:

- `NewsletterIssue`
- `Article`
- `AgendaItem`
- `UsefulLink`

A representative implementation is:

```python
from datetime import time

from pydantic import BaseModel, HttpUrl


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


class NewsletterIssue(BaseModel):
    title: str
    headline: str
    intro: str
    articles: list[Article] = []
    agenda: list[AgendaItem] = []
    links: list[UsefulLink] = []
    mattermost_url: HttpUrl
```

A serialized newsletter issue may be represented as:

```json
{
  "title": "Daily Builder Brief",
  "headline": "Ideas, events, and links to help you build better today.",
  "intro": "A curated daily digest for builders.",
  "articles": [
    {
      "title": "Article title",
      "description": "Short summary of the article.",
      "author": "Author name",
      "link": "https://example.com/article"
    }
  ],
  "agenda": [
    {
      "name": "Activity name",
      "start_time": "09:30:00"
    }
  ],
  "links": [
    {
      "title": "Useful resource",
      "link": "https://example.com"
    }
  ],
  "mattermost_url": "https://mattermost.example.com"
}
```

## Visual Design Considerations

The design should be clean, modern, and trustworthy:

- Use generous spacing between sections.
- Use clear typographic hierarchy for title, section headings, and cards.
- Prefer light backgrounds with subtle borders over heavy shadows.
- Use one accent color for buttons, links, and small highlights.
- Ensure cards and timeline rows remain readable in common email clients.

## Accessibility

The implementation shall:

- Maintain strong contrast for all text.
- Use semantic headings in order.
- Provide descriptive link text.
- Ensure the Mattermost button has a text label.
- Avoid relying on color alone to communicate hierarchy or status.

## Open Questions

- What is the final newsletter name?
- Should one article be promoted as a featured article?
- Should agenda times include timezone information?
- Should the Mattermost button link to a general workspace or a specific
  channel?
