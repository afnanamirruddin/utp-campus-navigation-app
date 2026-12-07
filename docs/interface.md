# Interface

This documents the FYP prototype as built (see the [README](../README.md#prototype-scope) for what it covers). The app has five screens, all portrait, with a blue `#0070CC` background, white text and rounded translucent-blue buttons. Moving between screens uses a fade animation.

The images below are drawn from the layout files (`.scm`) by `tools/render_screens.py`, so they match the source exactly in content, colours and order. Fonts, spacing and the status bar are approximate, so treat them as previews rather than phone screenshots. Run `python tools/render_screens.py` after changing a layout to refresh them.

| Login | Main | IRC | CSIMAL | Logout |
|---|---|---|---|---|
| ![Login](screens/Screen1.png) | ![Main](screens/Main.png) | ![IRC](screens/Info.png) | ![CSIMAL](screens/Info2.png) | ![Logout](screens/Logout.png) |

## Using the app

1. Open UTPNS, enter a login ID and password, and tap **Login**.
2. On **Main**, type where you want to go in **Enter location** (for example `Chancellor Hall UTP`) and tap **Directions**. Google Maps opens and starts turn-by-turn navigation to that place.
3. Tap **About POI** to pick a place from the list. Picking **Information Resource Centre** or **CSIMAL UTP** opens its info screen. **Return** takes you back to Main.
4. Tap **Logout**, then **Login** to go back to the login screen.

## Screen1: Login

Opens when the app starts.

| Component | Type | Details |
|---|---|---|
| `Image1` | Image | App logo `utpnavi.png`, 160 × 160 |
| `TextBox1` | TextBox | Hint "Login ID", 90% width |
| `PasswordTextBox1` | PasswordTextBox | Hint "Password", 90% width |
| `Button1` | Button | "Login" |

**Behaviour:** `Button1.Click` opens **Main**. In the prototype the ID and password aren't checked yet, so any input (or none) gets in.

## Main

| Component | Type | Details |
|---|---|---|
| `Image1` | Image | Campus map from Google Maps (`Capture.PNG`), full width, half the screen height |
| `TextBox1` | TextBox | Hint "Enter location", where the destination is typed |
| `ButtonDirections` | Button | "Directions" |
| `about` | ListPicker | "About POI", opens the list of places |
| `History` | Button | "History", disabled |
| `Logout` | Button | "Logout" |
| `ActivityStarter1` | ActivityStarter (not visible) | Starts Google Maps (`com.google.android.apps.maps`) with action `android.intent.action.VIEW` |

**Behaviour:**

- `Main.Initialize` fills the `about` list from the global variable `place`.
- `ButtonDirections.Click` sets `ActivityStarter1.DataUri` to `google.navigation:q=` + `TextBox1.Text` and starts the activity.
- `about.AfterPicking`: `Information Resource Centre` opens **Info** and `CSIMAL UTP` opens **Info2**. The other entries have no page yet, so picking them does nothing.
- `Logout.Click` opens **Logout**.
- The `History.Click` handler and a few leftover blocks (`global locate`, unused setters) are switched off in the Blocks editor.

**Points of interest** (`global place`):

| # | Entry | Detail screen |
|---|---|---|
| 1 | Chancellor Hall | – |
| 2 | Main Hall UTP | – |
| 3 | Block 21 UTP | – |
| 4 | Information Resource Centre | Info |
| 5 | HPC UTP | – |
| 6–11 | V1, V2, V3, V4, V5, V6 (student villages) | – |
| 12 | CSIMAL UTP | Info2 |
| 13 | CETAL UTP | – |

## Info: Information Resource Centre

Title "IRC". Scrollable.

| Component | Type | Details |
|---|---|---|
| `irc` | Image | `irc.JPG` |
| `Label2`–`Label11` | Label | Opening hours and contact details (below) |
| `Button1` | Button | "Return", opens **Main** |

Content as shipped:

- **Normal operation hours:** Mon–Fri 8.30 AM – 10.00 PM; Sat 9.30 AM – 1.00 PM; Sunday and public holidays closed.
- **Exam and study week:** Mon–Fri 8.30 AM – 12.00 AM; Sat and Sun 9.30 AM – 12.00 AM; public holidays 9.30 AM – 5.00 PM.
- **Contact:** +605 368 8486/8488, irc@utp.edu.my

These are the 2018 figures and may be out of date.

## Info2: CSIMAL

Title "CSIMAL". Scrollable.

| Component | Type | Details |
|---|---|---|
| `Image1` | Image | `_DSC7655.jpg`, 200 × 200 |
| `Label1` | Label | What CSIMAL (Centre for Student Internship, Mobility and Adjunct Lectureship) does |
| `Label10`, `Label11` | Label | +605-368 8381/8385, csimal@utp.edu.my |
| `Button1` | Button | "Return", opens **Main** |

## Logout

| Component | Type | Details |
|---|---|---|
| `Label1`, `Label2` | Label | "You have logout from the system." / "Click button to login again." |
| `Button1` | Button | "Login", opens **Screen1** |

## A note on screen switching

Every button uses App Inventor's `open another screen`, which stacks a new copy of the target screen instead of closing the current one. After a few rounds of Main → Info → Return, pressing the phone's Back button walks back through all of them. `close screen` on the Return buttons would fix it.
