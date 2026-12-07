# Design

This is a summary of the project's background and design, taken from the published paper (IJCSNS vol. 18 no. 10, 2018) and checked against the source. The original FYP report and diagrams were lost, so the diagrams here were redrawn from the code. Where the paper and the code disagree, the code wins and the difference is noted.

## Problem

Most UTP buildings are named by letter or number (Block N, Pocket D, Block 21), not by the departments inside them, and one building often holds several departments. New students, staff and visitors struggle to find venues, and so do people who have been on campus for years. The campus tour in orientation week helps for a few days at most.

## Survey

148 people answered: 133 students, 4 staff and 11 alumni.

| Question | Result |
|---|---|
| Been lost looking for a building, classroom or venue at UTP | 125 yes, 23 no |
| Arrived late because they couldn't find a venue | 119 |
| Orientation campus tour helped them remember locations | 16 yes, 74 maybe, 58 no |
| Look at their phone while walking to a venue | 46 often, 73 sometimes, 23 rarely, 6 never |
| An in-phone campus navigation system would be useful | 108 yes (73%), 32 neutral, 8 no |
| Other universities should have one too | 123 yes (83.1%), 21 neutral, 4 no |

## Compared with existing apps

As claimed in the paper (Table 1). In the source, "POI details" means the IRC and CSIMAL screens only, and there are no per-block details yet.

| | UTPNS | Google Maps | Waze |
|---|---|---|---|
| Navigation | Yes | Yes | Yes |
| UTP-specific POI details | Yes | No | No |
| Details of each block in a building | Yes | No | No |

UTPNS doesn't try to replace Google Maps. It hands the routing to Google Maps and adds the campus knowledge that Google Maps lacks: what a place is called locally, its opening hours, and who to contact.

## Requirements

From the paper, based on common navigation-app features:

| Requirement | Status in source |
|---|---|
| Sign in with the UTP login ID | UI only, nothing is checked |
| Directions to a campus location | Done, through Google Maps |
| Information about points of interest | Done for 2 of 13 places (IRC, CSIMAL) |
| History of past destinations, to pick again without retyping | Not done, button disabled |
| Continuous tracking of the user's position | Handled by Google Maps once navigation starts |
| Simple, easy-to-understand interface | One main screen, five buttons |

## Use cases

```mermaid
flowchart LR
    U([Student / staff / visitor])
    U --- L(Log in)
    U --- D(Get directions to a place)
    U --- P(View information about a POI)
    U --- H(View history):::todo
    U --- O(Log out)
    D -.-> GM[[Google Maps]]
    classDef todo stroke-dasharray: 5 5,color:#888
```

*View history* is dashed because it isn't implemented.

## Flow

```mermaid
flowchart TD
    A([Start app]) --> B[Login screen]
    B -->|Login| C[Main]
    C -->|Directions| D["google.navigation:q= + typed text"]
    D --> E[[Google Maps turn-by-turn navigation]]
    C -->|About POI| F{Which place?}
    F -->|Information Resource Centre| G[IRC info screen]
    F -->|CSIMAL UTP| I[CSIMAL info screen]
    F -->|anything else| C
    G -->|Return| C
    I -->|Return| C
    C -->|Logout| J[Logout screen]
    J -->|Login| B
```

## Tools

The paper lists: MIT App Inventor (used for the final app), Android Studio (looked at as an alternative), JustInMind (UI prototype), a test Android phone, a test server, and a development PC. Only the App Inventor project survived. No prototype files or server code remain.

## Limitations and future work

- **Login isn't connected to anything.** It should check the ID against the university's sign-in service or be removed.
- **Picking a POI doesn't fill in the destination.** Copying the picked name into the location box (or straight into the navigation intent) would save typing and avoid misspelt searches.
- **Only 2 of 13 POIs have info pages.** The rest need content. A list of records (name, block, hours, contact, photo) would scale better than one screen per place.
- **History** was planned but never built. App Inventor's `TinyDB` could store recent destinations.
- **Navigation relies on Google Maps search.** Searches by typed text can land on the wrong place. Using fixed coordinates for each POI (`google.navigation:q=<lat>,<lng>`) would be reliable.
- **Screens stack up.** Buttons open new copies of screens instead of closing the current one (see [interface.md](interface.md#a-note-on-screen-switching)).
- **Android only**, as noted in the paper.
