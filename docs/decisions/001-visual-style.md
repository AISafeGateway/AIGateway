# 001 – Visual style: colors, typography and layout

| | |
|---|---|
| **Status** | Accepted |
| **Date** | 2026-11-10 |
| **Decided by** | Lucía, Liam and Alexandru |
| **Applies to** | `web/` (chat, dashboard and admin screens) and the UI design deliverable |

## Summary

The web application uses the **Violeta ciber** palette (a dark purple and pink theme), **Inter** as the interface font and **JetBrains Mono** for prompts and logs. The layout is a fixed side menu plus a top bar, and the menu changes with the user's role.

![Violeta ciber palette and sample screen](assets/violeta-ciber-palette.png)


## Context

The project is a security tool, so the interface must be:

- **Clear:** an analyst has to see what was blocked and why at a glance.
- **Readable:** long prompts, logs and tables are the main content.
- **Recognizable:** it should look like a cybersecurity product, because the demo is part of the project's value.
- **Cheap to build:** the team has little web experience, so the style must be simple to implement with plain HTML, CSS and a little JavaScript.

We compared six palettes (Noche SOC, Terminal verde, Escudo claro, Violeta ciber, Grafito y ámbar and Claro estilo Apple) and the team chose Violeta ciber.

## Decision

### Colors

| Role | Name | Hex | Used for |
|---|---|---|---|
| Background | `--color-bg` | `#0F0B1E` | Page background |
| Surface | `--color-surface` | `#1A1430` | Cards, panels, tables |
| Text | `--color-text` | `#EDE9FE` | Main text |
| Primary | `--color-primary` | `#8B5CF6` | Buttons, active menu item, key actions, charts |
| Accent | `--color-accent` | `#F472B6` | Highlights, links, secondary chart series |
| Allowed | `--color-allow` | `#34D399` | Decision **allow** |
| Masked | `--color-mask` | `#FBBF24` | Decision **mask** (sensitive data hidden) |
| Blocked | `--color-block` | `#FB7185` | Decision **block** and errors |

The three state colors match the firewall's three decisions, so they mean the same thing on every screen.

### Contrast (WCAG)

| Combination | Ratio | Level |
|---|---|---|
| Text on background | 16.3:1 | AAA |
| Text on surface | 14.9:1 | AAA |
| Primary on background | 4.6:1 | AA |
| Primary on surface | 4.2:1 | Large text and UI elements only |
| Accent on background | 7.3:1 | AAA |
| Allowed, masked and blocked on surface | 9.2:1, 10.6:1 and 6.6:1 | AAA for the first two, AA for blocked |

**Rule that follows from this:** do not use the primary color for small text on a surface. Use it for buttons, large headings, icons and chart bars. For small text on a surface, use the text or accent color.

Ratios were calculated with the WCAG formula. AA requires 4.5:1 for normal text (3:1 for large text and UI elements) and AAA requires 7:1.

### Typography

| Use | Font | Fallbacks |
|---|---|---|
| Interface | **Inter** | `-apple-system`, `BlinkMacSystemFont`, `"Segoe UI"`, `sans-serif` |
| Prompts, logs, code | **JetBrains Mono** | `ui-monospace`, `Menlo`, `Consolas`, `monospace` |

Inter is free (SIL Open Font License) and is the closest widely available match to Apple's SF Pro. SF Pro itself cannot be bundled in a web app, so Apple devices will only show it through the system font stack.

| Level | Size | Weight |
|---|---|---|
| Page title | 32 px | Bold |
| Section title | 22 px | Bold |
| Body text | 16 px | Regular |
| Small label | 12 px | Regular |
| Prompt or log text | 14 px | Mono, regular |

### Layout

- **Fixed side menu + top bar.** It is the pattern users already know from security dashboards.
- **The menu depends on the role** (the API must enforce the same rules, because hiding a link protects nothing):

  | Role | Menu |
  |---|---|
  | Employee | Chat only (lands directly on the chat after login) |
  | Analyst | Dashboard, Chat, Red teaming |
  | Admin | Everything, including Documents and Config |

- **Hierarchy:** key metrics (allowed, masked and blocked counts) at the top, detail and charts below.
- **Charts:** Chart.js, using the primary and accent colors.

### Screens

The six designed screens (login, chat, dashboard, layer configuration, documents and red teaming):

![All screens](design/screens-overview.png)

### Accessibility rules

1. **Never use color alone** to show a state. Always add text or an icon (for example the badge text `BLOCK` next to the red color).
2. Keep body text at 16 px or larger and respect the contrast table above.
3. Everything must be usable with the keyboard, with a visible focus outline.

## Design tokens

Copy this into the base stylesheet (for example `web/styles/tokens.css`) and use the variables everywhere instead of hard-coded colors:

```css
:root {
  --color-bg: #0F0B1E;
  --color-surface: #1A1430;
  --color-text: #EDE9FE;
  --color-text-muted: #898599;
  --color-primary: #8B5CF6;
  --color-accent: #F472B6;
  --color-allow: #34D399;
  --color-mask: #FBBF24;
  --color-block: #FB7185;

  --font-sans: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, Menlo, Consolas, monospace;

  --radius: 8px;
  --space: 8px;
}

body {
  background: var(--color-bg);
  color: var(--color-text);
  font-family: var(--font-sans);
  font-size: 16px;
}

code, pre, .prompt, .log {
  font-family: var(--font-mono);
  font-size: 14px;
}
```

`--color-text-muted` is a blend of the text and background colors (5.4:1 on the background) for secondary text.

## Why this palette

- It is the most **distinctive** of the six while keeping excellent text contrast.
- The purple and pink pair gives a modern look that fits a project about AI security.
- Dark themes are common in security and monitoring tools, and many people find them more comfortable for long log-reading sessions.
- The allowed, masked and blocked colors are clearly different from each other and from the primary color.


