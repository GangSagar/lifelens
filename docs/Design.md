# Design Guidelines: LifeLens

## Table of Contents
1. [Design Philosophy](#1-design-philosophy)
2. [Color Palette (Dark Mode First)](#2-color-palette-dark-mode-first)
3. [Typography](#3-typography)
4. [Component Design Guidelines](#4-component-design-guidelines)
5. [Layout & Wireframe Structures](#5-layout--wireframe-structures)
6. [Interactive Micro-Animations](#6-interactive-micro-animations)

---

## 1. Design Philosophy

LifeLens UI/UX is built to feel like a premium, state-of-the-art console—a dashboard that is highly interactive and visually stunning.
*   **Dark Mode First**: The base background uses a clean, deep slate-zinc dark shade. Bright, neon accents are used sparingly to focus attention on key metrics (active times, focus levels).
*   **Glassmorphism**: Cards and panels employ semi-transparent dark backdrops with subtle borders and blur effects (`backdrop-filter`) to achieve depth.
*   **Information Density**: Dashboards are dense yet clean, grouping widgets into clear sections (Overview, Coding, Sleep, Recommendations) with consistent spacing.

---

## 2. Color Palette (Dark Mode First)

We use custom HSL CSS variables configured within Tailwind:

| Token Name | HSL Value | Hex (Approx) | Purpose |
| :--- | :--- | :--- | :--- |
| `--background` | `240 10% 3.9%` | `#09090b` | Base application background |
| `--card` | `240 10% 5.9%` | `#0f0f12` | Widget card background |
| `--card-border` | `240 5.9% 15%` | `#27272a` | Glass border accents |
| `--primary` | `263.4 70% 50.4%` | `#7c3aed` | Brand primary color (Violet Accent) |
| `--focus` | `142.1 76.2% 36.3%` | `#16a34a` | Focus states, productive applications |
| `--distract` | `0 84.2% 60.2%` | `#ef4444` | Distraction states, idle limits |
| `--text-main` | `0 0% 98%` | `#fafafa` | Primary text headings |
| `--text-muted` | `240 5% 64.9%` | `#a1a1aa` | Explanations, subtitle text |

---

## 3. Typography

*   **Primary System Font**: **Inter** or **Outfit** (loaded via Google Fonts).
*   **Monospace Font**: **JetBrains Mono** for showing raw metrics, command snippets, code-related timelines, and timestamps.
*   **Font Weights**:
    *   `Light (300)`: Used for large metric numbers (e.g. `4h 32m` focus time).
    *   `Medium (500)`: Default body and card title text.
    *   `Bold (700)`: Page headings and primary navigation headers.

---

## 4. Component Design Guidelines

*   **Grid Layouts**: Dashboard utilizes CSS Grid with auto-fit boundaries to scale columns dynamically from mobile (1 column) to ultra-wide displays (4 columns).
*   **Analytics Charts (Recharts)**:
    *   Tooltips must be custom HTML with semi-transparent backgrounds and rounded corners.
    *   Gridlines must use `--card-border` with a low opacity.
    *   Bars, paths, and areas must use linear gradients transitions (e.g., violet-to-transparent) for a premium feel.
*   **Streaks & Goals**: Displays utilize rings or glowing status indicators displaying current progress (e.g., 5-day focus streak glowing amber).

---

## 5. Layout & Wireframe Structures

```
+---------------------------------------------------------------------------------+
|  LifeLens Logo   | Search...                [Device Status: Active]  (Profile)  |
+---------------------------------------------------------------------------------+
|  (Home) Dashboard|  TODAY'S TIMELINE                                            |
|  (Analytics)     |  [ 08:00 ] === VS Code (1.5h) =============================  |
|  (Focus Room)    |  [ 09:30 ] === Chrome: docs.nextjs.org (45m) ===============  |
|  (Settings)      |  [ 10:15 ] --- Slack / Email (Idle/Distraction) (15m) -----  |
|                  +--------------------------------------------------------------+
|                  | FOCUS SCORE  | TOP APPS        | AI INSIGHTS TODAY           |
|                  |    82/100    | 1. VS Code      | "You had a 3-hour uninterrupted|
|                  | [Green Ring] | 2. Brave        | coding block. Focus score is|
|                  |              | 3. Spotify      | up by 12% today."           |
+------------------+--------------+-----------------+-----------------------------+
```

---

## 6. Interactive Micro-Animations

*   **Hover Glow**: Cards should have a subtle drop-shadow or border color shift when hovered:
    ```css
    .premium-card {
      transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }
    .premium-card:hover {
      border-color: hsl(var(--primary) / 0.4);
      box-shadow: 0 0 20px hsl(var(--primary) / 0.1);
      transform: translateY(-2px);
    }
    ```
*   **Loading skeletons**: Visual cards show subtle opacity pulses during server data fetching.
