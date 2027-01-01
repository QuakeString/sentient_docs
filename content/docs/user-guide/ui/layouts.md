+++
title = "Layouts"
description = "How the widgets of a dashboard are arranged: the grid, a side layout beside the main one, and separate arrangements for phone, tablet and desktop."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
{{ video(n="3.4") }}

Each state of a dashboard has a **Main** layout, and can have a second one beside it. A layout is a grid on which you place and size widgets.

## Layout settings

In edit mode, click **Manage layouts** in the toolbar. Here you

- switch on a second layout: **Right** (or **Left**), with a **Divider** between the two;
- set how the width is shared: **Percentage width (%)** or **Fixed width (px)** with the **Fixed side**;
- open the **Layout settings** of each layout: number of columns, margin between widgets, background colour and image, and the **Mobile layout settings**.

A side layout is good for details: a list in the main layout, and the values of the picked machine beside it.

![The Manage layouts dialog: the layout and its breakpoints](/images/st/dashboard-layouts.webp)

## Other screen sizes

A layout can be arranged differently for each screen size, called a **breakpoint**:

| Breakpoint | For |
|---|---|
| **Default** | Every size that has no own arrangement |
| **Mobile (xs)** | Phones |
| **Tablet (sm)** | Tablets |
| **Laptop (md)** | Small screens |
| **Desktop (lg)**, **Desktop (xl)** | Large screens |

1. In **Manage layouts**, open **Breakpoints** and click **Add new breakpoint**.
2. Choose the **Breakpoint** and, with **Copy from**, which arrangement to start with.
3. In edit mode, pick the breakpoint in the toolbar and move and size the widgets for it. The other sizes stay as they are.

Without an own breakpoint for phones, the widgets of the default arrangement are stacked one under the other on a phone. Each widget then has, on its **Layout** tab under **Mobile**, an **Order**, a **Height**, and **Hide widget in mobile mode**.

On a phone, a side layout is not shown beside the main one. A widget action can open it: **Open right dashboard layout (mobile view)**.

## Related

- [Dashboards](/docs/user-guide/dashboards/)
- [Mobile app](/docs/mobile/)
