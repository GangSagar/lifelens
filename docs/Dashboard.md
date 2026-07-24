# Dashboard Interface Design: LifeLens

## Table of Contents
1. [Visual Interface Hierarchy](#1-visual-interface-hierarchy)
2. [Layout Structure & Panels](#2-layout-structure--panels)
3. [Interactive Timeline Widget](#3-interactive-timeline-widget)
4. [Analytics Visualization Widgets](#4-analytics-visualization-widgets)
5. [User Personalization & Custom Categories](#5-user-personalization--custom-categories)

---

## 1. Visual Interface Hierarchy

The LifeLens Dashboard is designed with an immersive dark theme, structured to show key insights immediately without causing visual fatigue.

```mermaid
graph TD
    DashboardLayout[App Layout: Sidebar + Top Nav]
    DashboardLayout --> OverviewTab[Overview Dashboard]
    DashboardLayout --> AnalyticsTab[Analytics Insights]
    DashboardLayout --> FocusTab[Focus Sessions]
    DashboardLayout --> SettingsTab[Sync & System Settings]

    OverviewTab --> MetricsRow[Key Metrics: Focus Score, Active Hours, Streaks]
    OverviewTab --> TimelineRow[Unified Daily Gantt Chart]
    OverviewTab --> InsightsRow[AI Daily Summary Markdown Panel]
```

---

## 2. Layout Structure & Panels

The interface splits components into modular sections:
*   **Sidebar Navigation**: Collapsible menu linking Dashboard tabs (Home, Analytics, Focus Room, Integrations, Settings).
*   **Global Top Bar**: Displays active profile, quick search bar, sync engine status indicator, and dynamic device indicator (e.g., "Active: 2 Devices syncing").
*   **Main Grid View**: Responsive 12-column layout dividing widgets. Large widgets (Timeline, AI summaries) span all 12 columns on mobile/tablet, while small widgets (Streaks, Top Apps) fit into 4-column blocks.

---

## 3. Interactive Timeline Widget

The timeline is a custom visual Gantt components rendering active slots:
*   **Data Structure**: Ingests an ordered array of normalized event timestamps.
*   **Zoom Controller**: Users can adjust time scale viewports (`1 hour`, `3 hours`, `24 hours`) via sliding ranges.
*   **Device Swimlanes**: Renders separate timeline lanes for Windows, Ubuntu, and Android devices, alongside a synthesized "consolidated lane".
*   **Interactive Tooltips**: Hovering over any slice opens a popup detailing the application name, window title, duration, category classification, and UTC-to-local timezone details.

---

## 4. Analytics Visualization Widgets

We use Recharts components styled to match our design system:

### 4.1 Focus Time Trends (Area Chart)
*   **X-Axis**: Days of the week / Dates of the month.
*   **Y-Axis**: Productive hours logged.
*   **Styling**: Area fill utilizes a gradient transitioning from violet (`#7c3aed`) to transparent.

### 4.2 Application Distribution (Donut Chart)
*   **Slices**: Top active applications (e.g., VS Code, Chrome, Terminal, Slack).
*   **Styling**: Segments utilize distinct accent colors representing categories (Productive: Green, Communication: Blue, Entertainment: Red).

### 4.3 Activity Heatmap (GitHub-Style Grid)
*   **Cells**: 52-week grid displaying daily focus scores.
*   **Colors**: Scales from dark slate (0-10 focus) to bright violet (90-100 focus score).

---

## 5. User Personalization & Custom Categories

To ensure metrics accurately reflect productivity, users can configure categorization filters:
*   **Rules Engine**: Users map keywords or regex matching application names and window titles to custom labels.
*   **Rules Example**:
    *   `app: "Code" OR title: ".py"` -> **Category**: `Coding` (Productivity weight: 1.0)
    *   `app: "Brave" AND title: "youtube.com"` -> **Category**: `Entertainment` (Productivity weight: 0.0)
    *   `app: "Slack" OR app: "Teams"` -> **Category**: `Communication` (Productivity weight: 0.5)
*   **Execution**: Category tags are applied during database fetching to instantly recalculate Focus Scores.
