# Changelog

Newest first. Entries are added automatically by `scripts/bump_version.js`
(via `deploy.bat`) - one line per deploy, in the format:

`## vX.Y.Z - YYYY-MM-DD HH:MM - message`

## v1.0.117 - 2026-12-09 16:47 - add daily keepalive cron so Supabase does not auto-pause; redeploy backend

## v1.0.116 - 2026-10-02 12:00 - redeploy backend to pick up ANTHROPIC_API_KEY

## v1.0.115 - 2026-10-01 14:24 - fix deprecated meta tag commit lazy import fix

## v1.0.114 - 2026-09-29 15:54 - fix backend regression lazy import anthropic to isolate coach route

## v1.0.113 - 2026-09-29 15:49 - add AI coach chat with claude sonnet 5.5

## v1.0.112 - 2026-09-14 17:20 - fix stored xss escape all free text user input in rendered html

## v1.0.111 - 2026-09-14 17:03 - pack popup action buttons into rows remove json payload debug view

## v1.0.110 - 2026-09-14 16:56 - add real manifest shortcuts for add workout and send week

## v1.0.109 - 2026-09-14 16:48 - fix send to garmin popup flat bottom corners

## v1.0.108 - 2026-09-14 16:45 - color the garmin sync icon orange for visibility

## v1.0.107 - 2026-09-14 16:43 - remove icons from packed action buttons to save space

## v1.0.106 - 2026-09-14 16:40 - add send icon to send day and send week to garmin buttons

## v1.0.105 - 2026-09-14 16:37 - pack all action buttons into two rows instead of stacking

## v1.0.104 - 2026-09-14 16:33 - put auto-generate and duplicate week buttons side by side

## v1.0.103 - 2026-09-14 16:24 - add related_applications and display_override to manifest

## v1.0.102 - 2026-09-14 16:14 - add digital asset links for the android app to hide the chrome address bar

## v1.0.101 - 2026-09-14 16:04 - add manifest screenshots for pwa store listing

## v1.0.100 - 2026-09-14 16:00 - add launch_handler focus-existing to manifest

## v1.0.99 - 2026-09-14 15:56 - fix pwabuilder manifest warnings for android packaging

## v1.0.98 - 2026-09-14 05:00 - smaller greeting font first name only

## v1.0.97 - 2026-09-14 04:56 - time of day greeting header move brand to menu

## v1.0.96 - 2026-09-13 14:16 - add duplicate last week button

## v1.0.95 - 2026-09-13 13:51 - Orange buttons now consistently mean send or commit data

## v1.0.94 - 2026-09-13 13:49 - Respect Android back button for popups and add iOS back button

## v1.0.93 - 2026-09-13 13:40 - Leave a bottom gap on tall popups so rounded corners do not look cut off

## v1.0.92 - 2026-09-13 13:36 - Start workout editor and week generator popups higher with rounded corners

## v1.0.91 - 2026-09-13 13:30 - Round the training plan popup bottom corners too

## v1.0.90 - 2026-09-13 13:23 - Fix training plan stats and races popups floating close button and rounded corners

## v1.0.89 - 2026-09-13 13:11 - Compact menu with profile prefs and zones as popups more spacing above add workout

## v1.0.88 - 2026-09-13 13:05 - Send week to Garmin button is no longer fixed to viewport bottom

## v1.0.87 - 2026-09-13 13:02 - Move account and Garmin connections into a Linked accounts popup

## v1.0.86 - 2026-09-13 13:00 - Move per-day add and send actions above auto-generate week

## v1.0.85 - 2026-09-13 12:55 - Move races plan and stats into the menu with a settings section recolor back to today button

## v1.0.84 - 2026-09-13 12:45 - Confirm before deleting a workout

## v1.0.83 - 2026-09-12 14:02 - Countdown week numbers on coach plan titles fix taper label and phantom week bugs

## v1.0.82 - 2026-09-12 13:48 - Revert Garmin needs_reauth change

## v1.0.81 - 2026-09-12 13:39 - Only require manual Garmin reconnect on real auth failure not transient errors

## v1.0.80 - 2026-09-12 13:28 - Move races to popup coach-style weekly plan fix RTL circles redesign add-race flow

## v1.0.79 - 2026-09-12 12:57 - Make races a popup and add coach-style weekly plan

## v1.0.78 - 2026-09-12 12:49 - Add full training roadmap for upcoming races

## v1.0.77 - 2026-09-12 12:43 - Fix day swipe direction by language

## v1.0.76 - 2026-09-12 12:36 - Fix settings drawer flicker and clarify trail race planning

## v1.0.75 - 2026-09-12 12:16 - Add trail runs and trail race planning

## v1.0.74 - 2026-09-02 15:56 - Deploy

## v1.0.73 - 2026-09-02 15:56 - fix unstyled email sign in link button

## v1.0.72 - 2026-08-29 15:38 - add email plus password sign in alongside Google

## v1.0.71 - 2026-08-29 15:02 - fix non-running workouts failing to upload to Garmin

## v1.0.70 - 2026-08-29 14:56 - per-user Garmin connections replace global GARTH_TOKEN

## v1.0.69 - 2026-08-29 14:35 - Deploy

## v1.0.68 - 2026-08-29 10:35 - race inline in kind row add tabata format

## v1.0.67 - 2026-08-29 10:25 - pin sheet top edge only height varies

## v1.0.66 - 2026-08-29 10:19 - anchor sheet to top on sport kind format switch

## v1.0.65 - 2026-08-29 10:10 - merge volume recovery crossfit wod formats

## v1.0.64 - 2026-08-29 09:57 - fix rtl swipe direction

## v1.0.63 - 2026-08-29 09:29 - pace based conversion step picker placement

## v1.0.62 - 2026-08-29 09:10 - fix sheet animation replay conditional time step picker

## v1.0.61 - 2026-08-29 09:02 - yoga 60min default time step picker distinct kind colors

## v1.0.60 - 2026-08-29 08:56 - fix unit conversion and mode toggle update docs

## v1.0.59 - 2026-08-28 15:22 - enter to format compact time distance row

## v1.0.58 - 2026-08-28 13:42 - distinct sport colors fix duplicate number fields

## v1.0.57 - 2026-08-28 13:20 - use exact reference icons for sports

## v1.0.56 - 2026-08-28 13:13 - redesign sport icons as figure pictograms

## v1.0.55 - 2026-08-28 13:07 - workout hierarchy yoga crossfit icons

## v1.0.54 - 2026-08-28 12:57 - Deploy

## v1.0.53 - 2026-08-28 12:35 - Deploy

## v1.0.52 - 2026-08-28 12:28 - Deploy

## v1.0.51 - 2026-08-28 12:19 - Deploy

## v1.0.50 - 2026-08-25 16:52 - add strength, rowing, elliptical workout types

## v1.0.49 - 2026-08-25 15:16 - fix stats sheet dead space

## v1.0.48 - 2026-08-22 12:03 - numeric race date format

## v1.0.47 - 2026-08-22 12:00 - Today link on date-jump calendar

## v1.0.46 - 2026-08-22 11:56 - date range tap opens calendar

## v1.0.45 - 2026-08-22 11:54 - race split table columns, send-day button

## v1.0.44 - 2026-08-22 11:49 - Deploy

## v1.0.43 - 2026-08-22 11:46 - single name field per language

## v1.0.42 - 2026-08-22 11:43 - Deploy

## v1.0.41 - 2026-08-22 11:40 - separate Hebrew/English profile name

## v1.0.40 - 2026-08-22 11:25 - Deploy

## v1.0.39 - 2026-08-22 11:23 - numeric DD/MM week date range

## v1.0.38 - 2026-08-22 11:07 - remove week-nav sub-line, fix RTL date range

## v1.0.37 - 2026-08-22 11:00 - fix focus loss typing race target/distance fields

## v1.0.36 - 2026-08-22 09:32 - move week-nav year, back-to-today icon

## v1.0.35 - 2026-08-22 09:28 - redesign add race form

## v1.0.34 - 2026-08-22 09:22 - Deploy

## v1.0.33 - 2026-08-22 09:19 - center date-jump dialog

## v1.0.32 - 2026-08-22 09:15 - fix date-jump sheet spacing and duplicate add-race label

## v1.0.31 - 2026-08-22 09:04 - Add month/year picker to date-jump calendar for faster distant-date navigation

## v1.0.30 - 2026-08-22 09:02 - Redesign jump-to-date calendar with circular cells and workout indicators

## v1.0.29 - 2026-08-22 08:44 - Show race pace plan: half-split summary elapsed time effort zones per split

## v1.0.28 - 2026-08-22 08:38 - Custom-themed calendar for jump-to-date instead of native picker

## v1.0.27 - 2026-08-22 08:29 - Promote races to header always show split strategy add jump-to-date

## v1.0.26 - 2026-08-22 08:19 - Deploy

## v1.0.25 - 2026-08-21 15:56 - Target-time planning in Settings Races fix race card mobile layout

## v1.0.24 - 2026-08-21 15:47 - Race target-time planner fix race card overflow feature races on settings hub

## v1.0.23 - 2026-08-21 15:37 - Race editing independent warmup/cooldown workouts HM/M chip labels

## v1.0.22 - 2026-08-21 15:25 - Add Tempo type compact type grid special distance-only Race editor

## v1.0.21 - 2026-08-21 15:19 - Fix duplicate settings-open lighter done-card style clearer stats button

## v1.0.20 - 2026-08-21 15:12 - Add search-info link to race cards

## v1.0.19 - 2026-08-21 15:09 - Fix settings double-blink redesign race cards with countdown and proper RTL

## v1.0.18 - 2026-08-21 15:03 - Modern SVG icons for stats and sync buttons

## v1.0.17 - 2026-08-21 15:00 - Declutter profile section: name next to avatar photo actions behind edit badge

## v1.0.16 - 2026-08-21 14:56 - Match completed runs to planned workouts by date as a fallback

## v1.0.15 - 2026-08-21 14:50 - Remove redundant day header fix back-to-today to select today

## v1.0.14 - 2026-08-21 14:42 - Deploy

## v1.0.13 - 2026-08-21 14:36 - Smarter units drill-in settings whole-screen swipe

## v1.0.12 - 2026-08-21 14:23 - Deploy

## v1.0.11 - 2026-08-21 11:31 - Per-run detail view: richer Garmin stats plus on-demand km splits

## v1.0.10 - 2026-08-21 11:22 - Deploy

## v1.0.9 - 2026-08-21 11:21 - Swipe through days settings drawer reorg compact sync button

## v1.0.8 - 2026-08-21 11:19 - Deploy

## v1.0.7 - 2026-08-21 11:15 - Deploy

## v1.0.6 - 2026-08-19 16:27 - Redesign segment editor: steppers, distance chips, unit toggle, warmup/cooldown switch

## v1.0.5 - 2026-08-16 14:56 - Fix avatar frame not filling circle, races silently lost on Save

## v1.0.4 - 2026-08-16 09:46 - Fix header avatar button being squeezed into an oval

## v1.0.3 - 2026-08-16 08:17 - Fix race data loss, photo crop editor, categorized settings, pull-to-refresh, rest-day illustrations

## v1.0.2 - 2026-08-16 07:46 - Light theme toggle, drawer contrast fix

## v1.0.1 - 2026-08-16 07:35 - Hamburger settings drawer, direction-aware side panel, version tracking
