import React from 'react'

// Original postcard illustration for the case file.
const paint = ['#ffe3a8', '#ffcf9a', '#f4ede0', '#ffe7b6', '#b1cec1', '#edaa83', '#fff1d2']
function House({ x, y, w = 54, h = 80, n = 0 }) {
  const cols = w > 54 ? 3 : 2
  const space = w / cols
  return (
    <g transform={`translate(${x} ${y})`}>
      <rect width={w} height={h} fill={paint[n % paint.length]} />
      <path d={`M-3 0l11 -12h${w - 18}l13 12z`} fill={n % 3 ? '#d86840' : '#a54f3a'} />
      <path d={`M-2 1h${w + 4}v3H-2z`} fill="#a45337" />
      <rect x={w - 14} y={-18} width="6" height="12" fill="#fff1cc" />
      <path d={`M${w - 15} -18h8v2h-8z`} fill="#a85435" />
      {Array.from({ length: Math.floor((h - 5) / 23) }, (_, row) => (
        <g key={row}>
          {Array.from({ length: cols }, (_, col) => (
            <g key={col} transform={`translate(${space * (col + 0.5) - 4} ${row * 23 + 9})`}>
              <rect x="-1" width="10" height="15" fill="#fff5df" />
              <rect
                x=".7"
                y="1"
                width="6.6"
                height="12"
                fill={((n + 1) * 7 + row + col) % 4 ? '#375f59' : '#66958a'}
              />
              <path d="M4 1v12M1 5h6" stroke="#e7dbaa" strokeWidth=".8" />
              {(row + col + n) % 3 !== 0 && (
                <path
                  d="M-4 14h16m-15-5h14m-14 0v5m3-5v5m3-5v5m3-5v5m3-5v5m3-5v5"
                  fill="none"
                  stroke="#375548"
                  strokeWidth=".9"
                />
              )}
            </g>
          ))}
        </g>
      ))}
      <path d={`M${w - 5} 4h5v${h - 4}h-5z`} fill="#743319" opacity=".14" />
    </g>
  )
}
function Tram() {
  return (
    <g transform="translate(462 69) rotate(-6)">
      <path d="M22 12L-14-28M56 17L22-21" stroke="#203f39" strokeWidth="3" />
      <path d="M-14-27L-12-30 25-22 23-19z" fill="#23433c" />
      <path d="M-42 116L86 124 95 137 54 143 -46 131Z" fill="#193e36" />
      <path d="M-44 24L-4 8 4 116 -44 125Z" fill="#b55b2e" />
      <path d="M-43 30L-4 16V66L-43 76Z" fill="#f4d598" />
      <path d="M-42 34L-6 22V62L-42 70Z" fill="#286359" />
      {[-37, -30, -20, -8].map((x, i) => (
        <path key={x} d={`M${x} ${32 - 3 * i}v41`} stroke="#e9bb75" strokeWidth="2.8" />
      ))}
      <path d="M-45 77L0 68V117L-45 126Z" fill="#d58330" />
      <path d="M-44 116L-2 108" stroke="#ad572d" strokeWidth="3" />
      <path
        d="M-4 11Q38-1 92 11V114Q52 126-4 115Z"
        fill="#fef2ce"
        stroke="#693e28"
        strokeWidth="2"
      />
      <path d="M-45 27L-4 7Q28-3 88 6L96 14Q51 6-4 14L-45 32Z" fill="#16463f" />
      <path d="M-5 64Q48 68 93 63V112Q47 124-5 113Z" fill="#ffb32e" />
      <path
        d="M-5 65Q40 71 92 65M-5 109Q44 119 93 108"
        fill="none"
        stroke="#b44d2c"
        strokeWidth="3.6"
      />
      <rect x="23" y="9" width="43" height="13" rx="2" fill="#143b35" />
      <text x="44.5" y="18.6" fontSize="10" fill="#fff5c4" textAnchor="middle" fontWeight="700">
        28
      </text>
      {[2, 32, 62].map((x, i) => (
        <g key={x}>
          <rect x={x} y={25} width="24" height="35" rx="3" fill="#1a4741" />
          <rect
            x={x + 2}
            y={27}
            width="20"
            height="31"
            rx="2"
            fill={i === 1 ? '#679e90' : '#89b4a4'}
          />
          <path d={`M${x + 3} 29h18l-18 16z`} fill="#c8e1cb" opacity=".65" />
          <path d={`M${x + 1} 34h22`} stroke="#1b463e" strokeWidth="2" />
        </g>
      ))}
      <path d="M35 57q0-9 7-10c-4-3-3-10 2-10s7 7 3 10q6 1 7 10z" fill="#214a44" />
      <path
        d="M-5 116Q44 126 94 115L94 122Q45 133-5 122ZM-45 123L-4 115V123L-45 130Z"
        fill="#153e36"
      />
      <path
        d="M10 84Q45 91 79 84M10 95Q46 102 79 95"
        fill="none"
        stroke="#914e2a"
        strokeWidth="1"
      />
      <circle cx="45" cy="92" r="11" fill="#1d453e" />
      <circle cx="45" cy="92" r="7.5" fill="#fff2c4" />
      <circle cx="43" cy="90" r="3.5" fill="#fffdf0" />
      <path d="M4 83v17M84 83v17" stroke="#215047" strokeWidth="3" />
    </g>
  )
}
export default function Lisbon() {
  return (
    <svg
      viewBox="0 0 706 218"
      className="lisbon"
      aria-hidden="true"
      preserveAspectRatio="xMaxYMax slice"
    >
      <defs>
        <linearGradient id="case-sky" x1="0" x2="0" y1="0" y2="1">
          <stop stopColor="#bcded6" />
          <stop offset=".63" stopColor="#ffedc5" />
        </linearGradient>
        <linearGradient id="case-fog">
          <stop stopColor="#f5f0df" />
          <stop offset=".36" stopColor="#f5f0df" stopOpacity="0" />
        </linearGradient>
        <pattern
          id="tile"
          width="24"
          height="7"
          patternUnits="userSpaceOnUse"
          patternTransform="rotate(-9)"
        >
          <path d="M0 6H24M10 0V6" fill="none" stroke="#fff3c9" opacity=".35" strokeWidth="1" />
        </pattern>
      </defs>
      <path d="M0 0H706V218H0z" fill="url(#case-sky)" />
      <circle cx="305" cy="72" r="50" fill="#ffb36b" />
      <path
        fill="#fff7d7"
        opacity=".9"
        d="M163 58h149l-30-3-18-6-30 3-25-4-19 6zm116 28h198l-40-4-15-6-37 1-19-7-22 11-25-1z"
      />
      <g stroke="#36635b" strokeLinecap="round" fill="none" strokeWidth="1.6">
        <path d="M222 32q7-1 11 5 2-7 10-8M205 42q5-1 8 4 1-5 7-6M366 53q6-2 12 4 2-8 11-9" />
      </g>
      <path d="M0 118Q135 76 207 113T370 110T565 91V156H0Z" fill="#99ba9c" />
      <path d="M0 139L140 107Q239 139 321 128T527 96V160H0Z" fill="#548c7d" />
      <path d="M0 143H514V218H0Z" fill="#71b8b0" />
      <path
        d="M128 152H356M196 164H350M226 176H315M280 186h120"
        stroke="#dbead3"
        strokeWidth="1.3"
      />
      <g stroke="#bf553c" strokeWidth="2.7" fill="none">
        <path d="M113 136L428 121M172 151V85l6 1v64M347 147V79h7v68M348 88h6M348 102h6M348 114h6" />
        <path strokeWidth="1.5" d="M78 129Q125 118 174 84Q257 157 351 78Q396 118 440 113" />
        {Array.from({ length: 14 }, (_, i) => (
          <path
            key={i}
            strokeWidth="1"
            d={`M${184 + 11.5 * i} ${91 + i * 8.4 - i * i * 0.6}V${132 - i * 0.5}`}
          />
        ))}
      </g>
      <g transform="translate(289 157)">
        <path fill="#fff9da" d="M0 11L9-6V11ZM11 11V-1l6 12z" />
        <path fill="#224b43" d="M-2 13H19L15 16H2Z" />
      </g>
      <path d="M460 86L535 74 590 47 704 70V192H333V139Z" fill="#649586" />
      <g transform="translate(355 126) scale(.63)">
        {Array.from({ length: 10 }, (_, n) => (
          <House
            x={n * 45}
            w={44}
            y={30 - ((n * 22) % 42) - n * 13}
            h={100 + n * 15}
            key={n}
            n={n + 2}
          />
        ))}
      </g>
      <path d="M168 218Q212 176 277 192T450 159L706 88V218Z" fill="#427464" />
      <path fill="#e5bd87" d="M242 218L706 135V218Z" />
      <path d="M282 218L706 146V218H262Z" fill="url(#tile)" />
      <path d="M303 222L715 155M420 223L715 166" stroke="#30453b" strokeWidth="4" />
      <path d="M310 217L715 152M417 220L715 163" stroke="#f7deab" strokeWidth="2.1" />
      <House x={345} y={155} w={36} h={38} n={3} />
      <House x={375} y={140} w={44} h={46} n={0} />
      <House x={545} y={82} w={55} h={82} n={3} />
      <House x={594} y={59} w={61} h={100} n={5} />
      <House x={655} y={23} w={58} h={126} n={4} />
      <path
        d="M201 -38Q406 64 705 13M362-14Q460 67 728 71M500 10L457 74M591 59L611-6"
        stroke="#285247"
        strokeWidth="1.5"
        fill="none"
      />
      <path d="M398 191L397 65M390 65H467" stroke="#254338" strokeWidth="3.5" fill="none" />
      <path d="M398 92L427 66M398 64L344 5" fill="none" stroke="#254338" strokeWidth="1.4" />
      <Tram />
      <path d="M658 180L646 80 612 67M649 103l24-51" stroke="#264e40" fill="none" strokeWidth="9" />
      {[
        [668, 49, 34],
        [691, 98, 45],
        [611, 68, 24],
        [645, 67, 24],
        [674, 20, 35],
        [623, 47, 24],
        [697, 29, 57],
      ].map(([x, y, r], i) => (
        <circle
          key={x}
          cx={x}
          cy={y}
          r={r}
          fill={['#437361', '#154f44', '#3f705b', '#245545'][i % 4]}
        />
      ))}
      <path
        d="M580 218q-9-29 21-25-6-25 21-22 4-17 24-10 8-27 29-17 1-18 37-19v100Z"
        fill="#153f36"
      />
      <path
        fill="#306754"
        d="M521 219q25-27 48-18 5-19 24-18 17 3 20 19 18-26 50-22 18 0 45-12v52Z"
      />
      <path d="M0 0H706V218H0Z" fill="url(#case-fog)" />
    </svg>
  )
}
