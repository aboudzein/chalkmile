import React from 'react'

// A ranger lookout in the same foothills as the course map.
function Pine({ x, y, h, color }) {
  return (
    <path
      transform={`translate(${x} ${y - h}) scale(${h / 100})`}
      fill={color}
      d="M0 0L-10 29 -6 27 -17 51 -11 48 -23 73 -16 70 -28 94 -3 89 -2 100 2 100 3 89 26 94 15 70 22 73 10 47 16 51 6 26 10 29Z"
    />
  )
}
export default function Ridge() {
  return (
    <svg
      viewBox="0 0 640 200"
      preserveAspectRatio="xMaxYMax slice"
      aria-hidden="true"
      className="ridge"
    >
      <defs>
        <linearGradient id="haze">
          <stop stopColor="#eaf2e9" />
          <stop offset=".46" stopColor="#eaf2e9" stopOpacity="0" />
        </linearGradient>
        <linearGradient id="sky" x2="0" y2="1">
          <stop stopColor="#d6e9df" />
          <stop offset="1" stopColor="#fff2cc" />
        </linearGradient>
        <pattern
          id="slope"
          width="4"
          height="6"
          patternUnits="userSpaceOnUse"
          patternTransform="rotate(56)"
        >
          <path d="M0 0V6" stroke="#fcf9da" strokeOpacity=".38" strokeWidth="1.3" />
        </pattern>
      </defs>
      <path fill="url(#sky)" d="M0 0H640V200H0z" />
      <circle cx="375" cy="78" r="55" fill="#ffbc70" />
      <path
        fill="#fffbdf"
        opacity=".85"
        d="M185 65h176l-28-4-10-5-26 1-17-8-17 1-19 8-25 1zm226-21h161l-40-4-19-6-18 1-17 6z"
      />
      <path
        fill="#adcebb"
        d="M0 140L142 96 165 102 202 84 241 91 311 62 320 68 332 66 396 96 424 79 437 84 570 48 640 60V200H0Z"
      />
      <path
        fill="#7caea0"
        d="M0 135L165 131 202 114 234 118 284 80 292 82 312 67 321 75 335 78 355 96 369 95 400 117 482 105 536 78 563 82 613 56 640 47V200H0Z"
      />
      <path
        fill="#f8f5da"
        d="M245 110L284 80 292 82 312 67 321 75 335 78 355 96 333 85 320 82 311 75 315 89 305 81 289 94 283 89Z"
      />
      <path fill="url(#slope)" d="M306 82L263 130 179 158 253 118 283 89 289 94Z" />
      <path
        fill="#49917f"
        d="M0 158L172 114 222 133 256 120 311 138 373 114 413 118 468 104 525 107 640 68V200H0Z"
      />
      <path d="M0 172Q128 115 232 149T406 144L640 100V200H0Z" fill="#256f60" />
      {Array.from({ length: 48 }, (_, i) => (
        <Pine
          key={i}
          x={148 + i * 11}
          y={172 - (0.12 * i * i) / 5 + 9 * Math.sin(i / 4)}
          h={12 + ((i * 13) % 23)}
          color="#256f60"
        />
      ))}
      <g transform="translate(456 39)">
        <path stroke="#243e32" strokeWidth="2" d="M22 4V-27" />
        <path d="M23-27l32 7-32 8Z" fill="#e5692d" />
        <g stroke="#163d34" strokeWidth="5" fill="none">
          <path d="M9 52L-4 125M61 52L74 125M20 52L12 116M51 52L57 116" />
          <path strokeWidth="3" d="M5 61L72 107M62 61L-2 107M4 86H66M0 103H68" />
        </g>
        <path d="M5 16H67V52H5Z" fill="#f4c37a" />
        <path d="M47 16H67V52H47Z" fill="#c36b39" />
        <path d="M-6 19L19 1H53L77 19Z" fill="#164839" />
        <path d="M-6 17L19 1H34L48 17Z" fill="#bf5b34" />
        <path d="M9 23H44V38H9Z" fill="#fff4ba" />
        <path d="M50 23H63V38H50Z" fill="#295347" />
        <path strokeWidth="2" stroke="#294b3c" d="M20 22V39M33 22V39M56 22V39" />
        <path
          d="M-10 51V40H80V51M-5 41v10m12-10v10m12-10v10m12-10v10m12-10v10m12-10v10m12-10v10m10-10v10"
          stroke="#163d34"
          strokeWidth="2"
          fill="none"
        />
        <path d="M-13 51H83V56H-13Z" fill="#153e31" />
      </g>
      <path fill="#124f43" d="M0 180L209 168Q305 193 397 158T527 144L640 95V200H0Z" />
      <path fill="url(#slope)" d="M209 168Q305 193 397 158T527 144Q460 156 388 183L315 200H200Z" />
      <path
        d="M477 141C456 151 511 146 473 161S387 171 369 201H403C431 174 485 180 502 161S459 148 487 141Z"
        fill="#ffdda0"
      />
      {[
        [226, 191, 63],
        [259, 204, 89],
        [290, 209, 60],
        [335, 204, 66],
        [359, 187, 39],
        [557, 161, 64],
        [581, 170, 95],
        [614, 177, 132],
        [641, 137, 85],
        [534, 184, 56],
        [494, 209, 49],
        [571, 204, 84],
        [630, 227, 110],
      ].map(([x, y, h], i) => (
        <Pine key={x} x={x} y={y} h={h} color={i < 9 ? '#174f41' : '#0a3c34'} />
      ))}
      <g fill="none" stroke="#276052" strokeWidth="1.7" strokeLinecap="round">
        <path d="M197 43q7-2 12 5 1-7 9-9M226 30q5 0 8 4 2-5 7-6M238 49q5-1 8 3 2-5 7-5" />
      </g>
      <path fill="url(#haze)" d="M0 0H640V200H0Z" />
    </svg>
  )
}
