# Final · Paper Pottery Wheel: A day in the studio

**Live:** https://hyeeee.github.io/histories-of-interaction-design/final/
**Slides:** https://hyeeee.github.io/histories-of-interaction-design/final/slides/ (arrow keys or click; F full screen, N speaker notes)
**Tool cards:** [pottery-tool-cards.pdf](pottery-tool-cards.pdf) (7 pages, print at 100%)

## The idea

I studied ceramics for my bachelor's degree in Korea, so I spent a lot of hours at the wheel, and it's nice to bring that memory back. These days I mostly work in software, and I started to miss making things the analog way: wet clay, the slow wheel, waiting overnight for the kiln.

So I made each ArUco marker a pottery tool. Each paper card is drawn like a real tool from my old studio, with its marker printed right on it. You show a card to the webcam and use it the way you would use the real tool, and a pot on screen responds.

The app is one day in the studio, told in five parts. The light through the studio window changes with the time of day:

| Time | What you do | Tool cards |
| --- | --- | --- |
| 9:00 AM · Throwing | Drop the clay, the wheel starts by itself, pull the walls up, press the floor, shape the rim, cut it off the wheel | Clay, your own hands, Sponge, Rib, Wire |
| 3:00 PM · Leather hard | The pot goes upside down on the wheel. Trim the foot ring and stamp your name on the bottom | Trimming tool, Name stamp |
| A week later · Glazing | The pot is bisque fired. Pour a glaze | Celadon, Snow white, Tenmoku |
| 11:00 PM · Firing | Carry the pot to the kiln, set it on the shelf, close the door and let it fire | Kiln |
| Next morning | Open the kiln door and see what came out | Shelf |

As in real pottery, the order matters. You can't pull walls before the clay is centered, the rib only works while the wheel spins, and you can't glaze a pot that's still wet.

## The kiln decides

The thing I remember most from school is opening the kiln. You never really know what comes out. A foot can split, and it's always frustrating. So in this version, firing can crack the foot, for the same reasons it happens in a real studio:

- The foot was never trimmed, so the bottom stayed thick. Thick and thin parts shrink at different speeds.
- The floor was not pressed down with the sponge.
- The walls were pulled very tall and thin, or the rim was pushed far out of line.
- The kiln was opened in the middle of the firing.

Doing everything right lowers the chance a lot, but not to zero. Sometimes the kiln just decides. Glazes also come out a little different every time. After the reveal, the page tells you what probably went wrong.

Every finished piece goes on a shelf in the studio, cracks and all. Hold up the shelf card to look back at everything you've made. The shelf is saved in your browser.

## The history of the idea

**Ubiquitous computing (Mark Weiser, 1991).** In *The Computer for the 21st Century*, Weiser imagined computers fading into everyday objects and activities. Here, the interface is a tool you already know how to hold, not a menu or a slider.

**Paper as an interface (Pierre Wellner's DigitalDesk, 1991–93).** Wellner's DigitalDesk used a camera above a real desk to read paper documents and respond to them. Paper Pottery Wheel uses the same setup: a camera watching paper on a table.

**Tangible Bits (Hiroshi Ishii and Brygg Ullmer, MIT Media Lab, 1997).** Ishii and Ullmer argued that digital information should be grasped and manipulated through physical objects. Each tool card is a small tangible handle for one action.

**Fiducial markers (ArUco, 2014, and js-aruco).** Square black-and-white markers give the camera an exact ID, position, rotation and size. I use rotation for the wheel and rib and presence for the other tools. This builds on our Week 3 paper controller and on Clement Zheng's *Printed Paper Markers*.

**Seamful design.** The camera view stays on screen and shows which tools it sees, and the hints say why a tool isn't working yet. The kiln is a seam I chose to keep: the result is not fully under your control, and the page explains what likely went wrong instead of hiding it.

**And a much older history: the potter's wheel.** People have thrown pots on wheels for thousands of years. Korean celadon from the Goryeo dynasty is one of the glazes here. The gestures in this prototype are the same ones potters still use. The project asks what computers would feel like if they were built around these old, embodied skills instead of the mouse and keyboard.

## Your own hands

The hands are not a card anymore. Once a camera is on, MediaPipe hand tracking finds your real hands in the picture and the 3D hands on the wheel follow them.

- Cup both hands around the clay and it centers faster.
- Lift your hands slowly to pull the walls up. Each upward pass is one pull, so lower your hands and lift again for taller walls, like real throwing.
- Move your hands closer together to narrow the pot, or apart to open it out.

In front of a laptop, lifting means moving your hands up the picture. With the phone looking down from above, lifting means bringing your hands up toward the phone.

## Phone as a top-down camera

Holding cards up to a laptop webcam doesn't feel like pottery. With a phone looking straight down at the table, you lay the tools on the wheel base the way you would at a real wheel.

1. On the computer, click **Use a phone, top-down**. A QR code and a 6 character code appear.
2. Scan the QR code with the phone (or open `phone.html` and type the code), then tap **Connect and start the camera**.
3. Mount the phone about 40 cm above the wheel base, back camera facing down.

The phone only streams its camera to the computer over WebRTC (PeerJS), and the computer reads the markers as before. Seen from above, two things work like the real studio: the clay only counts when it sits on the wheel base, and turning the wheel base paper itself spins the wheel. The phone screen also shows what the camera sees and the next hint, so you can work standing at the table. If the two devices can't find each other, put both on the same Wi-Fi or connect the computer to the phone's hotspot.

## How to run it

1. Print `pottery-tool-cards.pdf` at 100% and cut out the tools. Keep each white label and black square flat and uncovered.
2. Open the live link in Chrome, click **Walk into the studio**, then **Start camera**.
3. Hold the cards up to the webcam one at a time. Each marker should fill at least about 1/8 of the camera view.
4. After the kiln opens, hold up the shelf card to see your pieces, or the clay card to start a new day.
5. No camera? Hold the keys instead: 1 clay, 2 wheel (tap once), 3 hands, S sponge, 4/5 rib, C wire, T trim, N stamp, 6/7/8 glazes, 9 kiln, H shelf, 0 new day.

| Card | ID | How to use it |
| --- | --- | --- |
| Wheel base | 10 | Lay it in front of the camera |
| Clay | 11 | Show it |
| Hands | 13 | Backup only. Your real hands do this now (see below). The card still works: bring it closer to the camera |
| Rib | 14 | Tilt it left to narrow the neck, right to widen the rim. Keep it tilted right to open the pot into a wide, flat plate |
| Celadon / Snow white / Tenmoku | 15 / 16 / 17 | Hold it over the pot |
| Kiln | 18 | Hold it up to load the kiln and close the door. Keep it up until the firing finishes |
| Sponge | 19 | Hold it while the wheel spins |
| Wire | 20 | Hold it to cut the pot off |
| Trimming tool | 21 | Hold it while the wheel spins (the pot is upside down) |
| Name stamp | 22 | Hold it for a second to stamp the bottom |
| Shelf | 23 | Hold it to look at your shelf |

Built with three.js and js-aruco (Juan Mellado, MIT License). The cards are generated by `cards-src/make_cards.py`.
