# Final · Paper Pottery Wheel

**Live:** https://hyeeee.github.io/histories-of-interaction-design/final/
**Tool cards:** [pottery-tool-cards.pdf](pottery-tool-cards.pdf) (print at 100%)

## The idea

I studied ceramics for my bachelor's degree in Korea, so I spent a lot of hours at the wheel, and it's nice to bring that memory back. For this final I wanted each marker to work as a tool, so that using it feels like actually making a pot, but without clay, water or a kiln.

Each paper card is shaped like a real pottery tool and carries an ArUco marker. The webcam reads the markers, and a 3D pot on screen reacts to how you use each tool. The steps follow the real order of throwing a pot, one at a time:

| Tool card | Marker | What you do | What happens |
| --- | --- | --- | --- |
| Clay | ID 11 | Show it to the camera | A lump of clay drops onto the wheel |
| Wheel | ID 12 | Turn the card | The wheel spins and the clay centers. It slows down on its own, like a kick wheel |
| Hands | ID 13 | Bring the card closer to the camera | The walls are pulled up |
| Rib | ID 14 | Tilt the card left or right | The rim narrows into a vase or opens into a bowl |
| Glaze bottles | ID 15, 16, 17 | Hold a bottle over the pot | Celadon, snow white or tenmoku glaze pours down the pot |
| Kiln | ID 18 | Hold it over the wheel | The pot fires, glows, and comes out glossy |

Like real pottery, the order matters. You can't pull walls before the clay is centered, and the rib only works while the wheel is spinning. Sound is made in the browser: the motor hum, wet clay, the rib scraping, the glaze pouring and the kiln crackling.

## The history of the idea

**Ubiquitous computing (Mark Weiser, 1991).** In *The Computer for the 21st Century*, Weiser imagined computers fading into everyday objects and activities. Here, the interface is the tool you already know how to hold, not a menu or a slider.

**Paper as an interface (Pierre Wellner's DigitalDesk, 1991–93).** Wellner's DigitalDesk used a camera above a real desk to read paper documents and respond to them. Paper Pottery Wheel uses the same setup: a camera watching paper on a table.

**Tangible Bits (Hiroshi Ishii and Brygg Ullmer, MIT Media Lab, 1997).** Ishii and Ullmer argued that digital information should be grasped and manipulated through physical objects. Each tool card is a small "tangible" handle for one action.

**Fiducial markers (ArUco, 2014, and js-aruco).** Square black-and-white markers give the camera an exact ID, position, rotation and size, unlike fuzzy machine-learning guesses. I use rotation for the wheel and rib, size for the hands, and presence for clay, glaze and kiln. This builds on our Week 3 paper controller and Clement Zheng's *Printed Paper Markers*, which show how folding, sliding and tilting paper can become input.

**Seamful design (Chalmers and others, early 2000s).** The camera view stays on screen and shows which tools it sees. The system doesn't hide the seams: when a tool isn't working, you can see why (the card is too far away, or the wheel has stopped).

**And a much older history: the potter's wheel.** People have thrown pots on wheels for thousands of years. Korean celadon from the Goryeo dynasty is one of the glazes in this project. The gestures in this prototype, kicking the wheel, pulling the walls up and shaping the rim, are the same ones potters still use. The project asks what it would feel like if computers were built around these old, embodied skills instead of the mouse and keyboard.

## How to run it

1. Print `pottery-tool-cards.pdf` at 100% and cut out the cards. Keep the white border around each marker.
2. Open the live link in Chrome and click **Start camera**.
3. Hold each tool card in front of the webcam, in order. Each marker should take up at least about 1/8 of the camera view.
4. No camera? Hold keys 1–9 instead (0 starts over). **Save image** downloads your finished pot.

Built with three.js and js-aruco (Juan Mellado, MIT License).
