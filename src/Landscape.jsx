import React from 'react'
// Original contour drawing. Each band follows a different elevation profile.
export default function Landscape({ position }) {
  const road = 'M244 227 Q297 211 355 198 C461 181 319 169 392 154 C450 143 527 154 535 125'
  const path = React.useRef(null)
  const [pin, place] = React.useState(null)
  React.useEffect(() => {
    if (position !== undefined && path.current) {
      place(path.current.getPointAtLength(position * path.current.getTotalLength()))
    }
  }, [position])
  const fade = React.useId()
  const layers = [
    [
      '#dbe8dc',
      'M0 163 Q95 110 143 134T240 131L297 98L325 112L398 52L440 85L494 38L562 88L614 42L640 65',
    ],
    ['#a2c7b5', 'M0 214Q87 130 171 163T359 127Q425 95 490 122T640 74'],
    ['#599880', 'M0 241Q72 194 176 187T333 166Q405 134 458 142T640 111'],
    ['#29725b', 'M0 265Q177 250 255 206T443 174Q540 191 640 124'],
    ['#145644', 'M0 296Q223 231 378 214T640 163'],
  ]
  return (
    <svg
      className="landscape"
      aria-hidden="true"
      viewBox="0 0 640 238"
      preserveAspectRatio="xMaxYMax slice"
    >
      <defs>
        <linearGradient id={fade}>
          <stop stopColor="#ecf2e8" />
          <stop offset=".36" stopColor="#ecf2e8" stopOpacity="0" />
        </linearGradient>
      </defs>
      <circle cx="445" cy="72" r="44" fill="#fab269" />
      {[0, 1, 2].map((i) => (
        <path
          key={i}
          stroke="#679886"
          fill="none"
          strokeWidth="1.5"
          d="M0 0q6 -2 11 4q3 -7 11 -7"
          transform={
            'translate(' +
            (293 + i * 28) +
            ' ' +
            [66, 45, 61][i] +
            ') scale(' +
            [0.7, 1, 0.5][i] +
            ')'
          }
        />
      ))}
      {layers.map(([color, d], i) => (
        <g key={i}>
          <path fill={color} d={d + 'V320H0Z'} />
          {Array.from({ length: 15 }, (_, j) => (
            <path
              d={d}
              key={j}
              stroke="#fbf7db"
              fill="none"
              opacity=".34"
              strokeWidth=".85"
              transform={'translate(0 ' + (j * 6 + 3) + ')'}
            />
          ))}
        </g>
      ))}
      <path
        fill="#fff1c6"
        d="M223 240Q260 210 367 203C494 195 334 175 405 159C458 147 552 153 535 124Q548 153 404 156C328 162 460 188 360 190Q211 192 153 240Z"
      />
      <g fill="#174f40">
        {[
          [567, 156, 1.2],
          [592, 164, 1.7],
          [610, 167, 1.1],
          [312, 180, 0.7],
          [300, 176, 1],
          [280, 185, 1.4],
          [423, 193, 0.6],
          [439, 198, 0.9],
        ].map(([x, y, s]) => (
          <path
            key={x}
            transform={'translate(' + x + ' ' + y + ') scale(' + s + ')'}
            d="M-1 0v-8h-9l6-11h-4l6-11h-3l5-13 6 13H3l6 11H5l6 11H1V0Z"
          />
        ))}
      </g>
      <path d="M535 125V66" stroke="#1a4a3d" strokeWidth="2.5" strokeLinecap="round" />
      <path d="M536 66l36 10-36 11Z" fill="#e86832" />
      <path fill={`url(#${fade})`} d="M0 0h640v238H0z" />
      <path ref={path} d={road} fill="none" />
      {pin && position < 1 && (
        <g transform={`translate(${pin.x} ${pin.y})`}>
          <ellipse rx="12" ry="3" fill="#163e3077" />
          <path
            d="M0 0 C-5-7-17-19-17-30 A17 17 0 0 1 17-30 C17-19 5-7 0 0Z"
            fill="#d85625"
            stroke="#fffaf0"
            strokeWidth="3"
          />
          <circle cy="-30" r="6" fill="#fffaf0" />
        </g>
      )}
    </svg>
  )
}
