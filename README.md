<img src="assets/rinchen.svg" alt="Hey, I'm Rinchen in early 20s. Heading into law, building for the web." width="100%">
<a href="https://music.apple.com/us/album/%E9%99%BD%E3%81%A0%E3%81%BE%E3%82%8A%E3%81%AE%E5%AF%92%E3%81%95/1727673553?i=1727673554"><img src="assets/song.svg" alt="Play the song: 陽だまりの寒さ by Rory in early 20s, on Apple Music" width="100%"></a>

<br>

I'm a high-school student in Ulaanbaatar, Mongolia, applying to study **law** in 2027. Alongside that I build
things for the browser: study tools, a music app, a horror game and two NASA map projects. I like knowing how rules work, whether
they're in a legal code or in a codebase. The header is a nod to the producer Rory in early 20s.

**[Hearth](#hearth)** · **[Plain Earth](#plain-earth)** · **[PulseDeck](#pulsedeck)** · **[Saltmarrow](#saltmarrow)** · **[UApplication Tracker](#uapplication-tracker)** · [Other work](#other-work) · [Writing](#writing) · [Toolbox](#toolbox)

<br>

## Selected work

<br>

<div align="center">
  <h3 id="hearth">Hearth</h3>
  <p><b>Hear NASA's views of Earth.</b><br>
  Turns NASA Earth Information Center visualizations into sound, for blind and low-vision listeners first.
  Built with team RUSTMN for NASA Space Apps 2026.</p>
  <a href="https://hearth-lake.vercel.app/">
    <img src="https://raw.githubusercontent.com/atuuuuuuu/earth-jukebox/main/public/media/01_night_lights/change-eic.webp" width="100%" alt="NASA's map of how night lights changed between 2012 and 2023, one of Hearth's tracks">
  </a>
  <p>
    <a href="https://hearth-lake.vercel.app/"><img src="https://img.shields.io/badge/Live_site-b7791f?style=for-the-badge" alt="Live site"></a>
    <a href="https://github.com/atuuuuuuu/earth-jukebox"><img src="https://img.shields.io/badge/Source-24292f?style=for-the-badge&logo=github&logoColor=white" alt="Source on GitHub"></a>
  </p>
</div>

- **Eight tracks** of real NASA data: night lights, air quality, ocean currents, CO₂, lightning, aerosols,
  sea temperature and El Niño.
- **A line crosses the picture and whatever it crosses plays.** North sounds higher and in the left ear.
- **Usable without sight:** keyboard only, screen-reader friendly, and the player answers "Where am I?" at any moment.
- **My part:** the ocean-currents lesson, the El Niño track, the globe map builder, and test and
  CI fixes.

<sub><b>Stack</b> &nbsp; JavaScript · Web Audio · WebGL · Python · NumPy · GitHub Actions · Vercel</sub>

<br><br>

<div align="center">
  <h3 id="plain-earth">Plain Earth</h3>
  <p><b>NASA's maps in plain words.</b><br>
  A 3D globe you can turn and zoom, for people who can see a scientific map but can't read it.
  The sister site of Hearth.</p>
  <a href="https://plain-earth.vercel.app">
    <img src="assets/plain-earth.webp" width="100%" alt="Plain Earth showing how warm the sea is on a 3D globe, with a play button for October 2022">
    <img src="assets/plain-earth-el-nino.webp" width="49%" alt="Plain Earth in October 2026: El Niño as a red ridge across the Pacific">
    <img src="assets/plain-earth-lights.webp" width="49%" alt="Plain Earth showing city lights over Europe, the Middle East and India">
  </a>
  <p>
    <a href="https://plain-earth.vercel.app"><img src="https://img.shields.io/badge/Live_site-0d7f8a?style=for-the-badge" alt="Live site"></a>
    <a href="https://github.com/pofshhhh/plain-earth"><img src="https://img.shields.io/badge/Source-24292f?style=for-the-badge&logo=github&logoColor=white" alt="Source on GitHub"></a>
  </p>
</div>

- **Six maps, one rule:** taller and brighter means more. El Niño, city lights, dirty air, warm seas, lightning and dust.
- **Pick any place** and get one plain sentence about it.
- **Press play** to watch five years of sea temperatures, or 12 years of city lights.
- **Also in there:** short tours, a film, a guessing game and then-and-now views.

<sub><b>Stack</b> &nbsp; JavaScript · three.js · Python · NumPy · OpenCV · Vercel</sub>

<br><br>

<div align="center">
  <h3 id="pulsedeck">PulseDeck</h3>
  <p><b>A music streaming app where even the music is made from code.</b><br>
  8 made-up artists and 24 tracks. Scripts wrote the sound and drew every cover.</p>
  <a href="https://github.com/pofshhhh/pulsedeck">
    <img src="assets/pulsedeck.webp" width="100%" alt="PulseDeck's home screen: liked songs, recently played covers and daily mixes on a dark background">
  </a>
  <p><img src="https://raw.githubusercontent.com/pofshhhh/pulsedeck/main/public/covers/grout.svg" width="16%" alt=""> <img src="https://raw.githubusercontent.com/pofshhhh/pulsedeck/main/public/covers/coin-return.svg" width="16%" alt=""> <img src="https://raw.githubusercontent.com/pofshhhh/pulsedeck/main/public/covers/exit-41.svg" width="16%" alt=""> <img src="https://raw.githubusercontent.com/pofshhhh/pulsedeck/main/public/covers/kindling.svg" width="16%" alt=""> <img src="https://raw.githubusercontent.com/pofshhhh/pulsedeck/main/public/covers/last-tram.svg" width="16%" alt=""> <img src="https://raw.githubusercontent.com/pofshhhh/pulsedeck/main/public/covers/slow-weather.svg" width="16%" alt=""></p>
  <p>
    <a href="https://github.com/pofshhhh/pulsedeck"><img src="https://img.shields.io/badge/Source-24292f?style=for-the-badge&logo=github&logoColor=white" alt="Source on GitHub"></a>
  </p>
</div>

- **A full app:** accounts, a player with a queue, daily mixes and a yearly Rewind.
- **Bring your own likes:** import the names of your liked songs from a Spotify export.
- **No packages to install:** `npm start` runs it on your computer, with a demo account to look around.

<sub><b>Stack</b> &nbsp; Node.js · SQLite · JavaScript · Python · NumPy</sub>

<br><br>

<div align="center">
  <h3 id="saltmarrow">Saltmarrow</h3>
  <p><b>A horror game that looks like a worn VHS tape from 1986.</b><br>
  A radio operator picks up her missing son's voice, coming from an old sea house that was once a children's hospital.
  She walks out at low tide. Then the way back goes under water.</p>
  <a href="https://saltmarrow-two.vercel.app">
    <img src="assets/saltmarrow.webp" width="100%" alt="Saltmarrow: a dark staircase with a torn red carpet, lit by a small flame, and a nun standing at the top">
    <img src="assets/saltmarrow-theatre.webp" width="49%" alt="Saltmarrow: a figure behind bent bars in the flooded operating theatre">
    <img src="assets/saltmarrow-library.webp" width="49%" alt="Saltmarrow: the records room, with full shelves and papers on a table">
  </a>
  <p>
    <a href="https://saltmarrow-two.vercel.app"><img src="https://img.shields.io/badge/Play-c8452c?style=for-the-badge" alt="Play Saltmarrow in the browser"></a>
  </p>
</div>

- **Four ways to play:** a story with three endings, a shuffled version, and two shorter modes with their own monsters.
- **She hunts by sound.** Walk softly, hide under beds, crawl through vents, and put out your lamp.
- **Made from scratch:** its own 3D renderer, models and sound, with no game engine.
- **Good to know:** it has jump scares, and it needs a computer with a keyboard and mouse.

<sub><b>Stack</b> &nbsp; JavaScript · WebGL · Web Audio · Blender · Vercel</sub>

<br><br>

<div align="center">
  <h3 id="uapplication-tracker">UApplication Tracker</h3>
  <p><b>Your university applications, as a 3D campus.</b><br>
  Every university you add is a building. Finish what it asks for and the building goes up.</p>
  <a href="https://pofshhhh.github.io/UApplication-Tracker/">
    <img src="assets/uapplication-tracker-campus.webp" width="100%" alt="UApplication Tracker: a sunny 3D campus with five example universities, some finished and some still see-through outlines with cranes beside them">
    <img src="assets/uapplication-tracker-edit.webp" width="100%" alt="One half-built university close up, next to its list of requirements with four of six ticked">
  </a>
  <p>
    <a href="https://pofshhhh.github.io/UApplication-Tracker/"><img src="https://img.shields.io/badge/Try_it-b8432b?style=for-the-badge" alt="Try UApplication Tracker"></a>
    <a href="https://github.com/pofshhhh/UApplication-Tracker"><img src="https://img.shields.io/badge/Source-24292f?style=for-the-badge&logo=github&logoColor=white" alt="Source on GitHub"></a>
  </p>
</div>

- **Search to add:** pick a university and its country, acceptance rate, SAT range and IELTS minimum are filled in.
- **Tick and watch it build:** mark what each university needs, and every finished item adds to its building.
- **See what is urgent:** a red light means a deadline within 14 days, and flags show where each application stands.
- **Chance estimate** with the reasons shown, so you can see why a school is a reach, target or safety.
- **No account needed:** data stays in your browser, with export and import for backups.

<sub><b>Stack</b> &nbsp; JavaScript · three.js · HTML · CSS</sub>

<br><br>

## Other work

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/pofshhhh/Sat-Seat-Tracker"><img src="assets/sat-seat-tracker-3d.webp" width="100%" alt="SAT Seat Tracker: exam desks on a city square in Ulaanbaatar at dusk, one per test center, with lamps lit where seats are open"></a>
      <br><b><a href="https://github.com/pofshhhh/Sat-Seat-Tracker">SAT Seat Tracker</a></b> &nbsp;<sub>Python · three.js</sub><br>
      Shows every SAT test center as a desk on a 3D city square: lamp on means seats are open. Works for 176 countries,
      sounds an alarm when a seat opens, and checks Mongolia around the clock.
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/pofshhhh/mindmap"><img src="assets/mindmap.webp" width="100%" alt="A colourful mind map of an example study vault, from folders to notes to links"></a>
      <br><b><a href="https://github.com/pofshhhh/mindmap">Mind map</a></b> &nbsp;<sub>Python</sub><br>
      Turns an Obsidian vault into a mind map you can click through in the browser.
    </td>
  </tr>
</table>

**SAT Practice** &nbsp;<sub>private for now</sub><br>
A question bank with 2,170 questions for the digital SAT: practice by skill, filter by difficulty and check
grid-in answers, with printable answer keys and solutions.

<br>

## Writing

Research papers on **corporate law** and on **strict law and corruption in China**, written as part of my
preparation to study law.

<br>

## Toolbox

<a href="#toolbox"><img src="https://skillicons.dev/icons?i=js,html,css,py,nodejs,ts,nextjs,git,github,githubactions,vercel&perline=11" alt="JavaScript, HTML, CSS, Python, Node.js, TypeScript, Next.js, Git, GitHub, GitHub Actions, Vercel" width="480"></a>

<br>

<div align="center">
  <sub>Have an idea or found a bug? Open an issue on any of my public repos.</sub>
</div>
