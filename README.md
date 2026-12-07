# UTPNS: UTP Navigation System

An Android app that helps students, staff and visitors find their way around the Universiti Teknologi PETRONAS (UTP) campus. Most buildings there are named by letter (Block N, Block L, Pocket D), which tells you nothing about what's inside, so the app maps department and venue names to directions and shows opening hours and contact details for selected points of interest (POI).

Built with [MIT App Inventor](https://ai2a.appinventor.mit.edu/) as my final year project for the Bachelor of Information Technology at UTP (2018), supervised by Dr. Mohd Hilmi Hasan.

> **Status: prototype.** This is the proof of concept built within the 14-week FYP timeline. It shows the core idea working (campus places → Google Maps directions, plus POI info pages). Login, history and most POI pages were left as placeholders for later work. See [Prototype scope](#prototype-scope).

<p>
  <img src="docs/screens/Screen1.png" width="180" alt="Login screen">
  <img src="docs/screens/Main.png" width="180" alt="Main screen">
  <img src="docs/screens/Info.png" width="180" alt="IRC info screen">
</p>

*Previews drawn from the layout files, not phone screenshots.*

## Documentation

- [docs/interface.md](docs/interface.md): every screen, its components and what each button does, plus a short user guide
- [docs/design.md](docs/design.md): problem, survey results, requirements, use case and flow diagrams, limitations and future work

## Paper

> A. Amirruddin and M. H. Hasan, "Mobile Navigation Application for the University: A Case Study," *IJCSNS International Journal of Computer Science and Network Security*, vol. 18, no. 10, pp. 113–119, Oct. 2018.

The paper covers the motivation, a survey of 148 students, staff and alumni (125 had been lost on campus at least once, 119 had arrived late because they could not find a venue), a comparison with Google Maps and Waze, and the app itself.

## Screens

```
Screen1 (Login) ──► Main ──┬─► Directions → opens Google Maps navigation to the typed place
       ▲                   ├─► About POI ──┬─► Info  (Information Resource Centre) ──► back to Main
       │                   │               └─► Info2 (CSIMAL)                      ──► back to Main
       └──── Logout ◄──────┴─► Logout
```

| Screen | What it does |
|---|---|
| `Screen1` | Login ID and password fields with a Login button |
| `Main` | Campus image, a location text box, **Directions**, **About POI**, **History** and **Logout** |
| `Info` | Information Resource Centre (IRC): normal and exam-week opening hours, phone, email |
| `Info2` | CSIMAL (Centre for Student Internship, Mobility and Adjunct Lectureship): description, phone, email |
| `Logout` | Confirmation message and a button back to login |

**Directions** builds a `google.navigation:q=<text>` intent and hands it to Google Maps, so the actual routing and GPS tracking happen in Google Maps.

**About POI** lists 13 places: Chancellor Hall, Main Hall UTP, Block 21 UTP, Information Resource Centre, HPC UTP, V1 to V6 (student villages), CSIMAL UTP and CETAL UTP.

## Prototype scope

The FYP ran for 14 weeks, so the prototype focused on proving the main flow: pick or type a campus place, get directions, and read details about key venues. The paper describes the full design. This table shows how much of it the prototype covers.

The original drive with the full FYP documentation was lost, so this repo is rebuilt from the exported `.aia` project and the published paper.

| Feature in the design | Prototype |
|---|---|
| Directions to a campus location | ✅ Done, through Google Maps. The place name is typed in. |
| POI details | 🟡 Sample pages for 2 venues (IRC, CSIMAL). The other 11 places are listed but have no page yet. |
| Login with the university ID | 🟡 Screen mock-up only. Credentials aren't checked. |
| History of past destinations | ⏳ Planned. The button is there but disabled. |
| Continuous tracking | ✅ Handled by Google Maps during navigation. |

Next steps are listed in [docs/design.md](docs/design.md#future-work).

The paper also mentions Android Studio, a test server and a JustInMind prototype. None of those files survived, only the App Inventor project.

## Project layout

```
youngandroidproject/project.properties   app name, version (1.0.3), icon, theme, min SDK 14
src/appinventor/ai_afnanbs7/UTPNS/
    <Screen>.scm                         screen layout (components and properties, JSON)
    <Screen>.bky                         screen logic (Blockly XML)
assets/                                  images used by the app
tools/build.py                           checks the project and packs it into an .aia
tools/render_screens.py                  redraws docs/screens/*.png from the layouts (needs Chrome or Edge)
docs/                                    interface and design documentation
```

`assets/MappingUTPcampusv5.jpg` (campus map) and `assets/11084987.jpg` (hall photo) are in the project but not used by any screen.

## Build and run

You need Python 3 and an MIT App Inventor account.

1. Pack the project:

   ```powershell
   python tools/build.py
   ```

   This checks that every screen has its layout and blocks, every screen a block opens exists, and every image a screen uses is in `assets/`. Then it writes `dist/UTPNS.aia`.

2. In App Inventor, go to **Projects → Import project (.aia) from my computer** and choose `dist/UTPNS.aia`.
3. Run it with the **AI Companion** app on an Android phone (**Connect → AI Companion**), or build an APK with **Build → Android App (.apk)**.

Directions need Google Maps installed on the phone.

To save changes made in App Inventor back to this repo, export the project (**Projects → Export selected project (.aia)**), remove the old project folders so deleted screens and images don't come back, then unzip the export into the repo root:

```powershell
Remove-Item -Recurse -Force src, assets, youngandroidproject
```

```powershell
Expand-Archive UTPNS.aia -DestinationPath . -Force
```

## Image credits

The campus map is © Syahir Halim, and building photos belong to UTP. They are kept here only because the app references them.
