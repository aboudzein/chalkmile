import React from 'react'

// Small illustrations for Northstar's correspondence. The labels and values are live HTML.
const ink = '#18483f',
  paper = '#fffcf1',
  gold = '#ffbb43',
  pine = '#1b6654',
  terra = '#db693b'
function Page() {
  return (
    <>
      <g transform="rotate(-6 56 40)">
        <rect x="19" y="13" width="74" height="52" rx="5" fill="#78aa9e" stroke={ink} />
        <rect x="16" y="10" width="74" height="52" rx="5" fill={paper} stroke={ink} />
        <path d="M16 21v-6q0-5 5-5h64q5 0 5 5v6z" fill="#8cc6b7" stroke={ink} />
        <circle cx="22" cy="15.6" r="1.65" fill={ink} />
        <circle cx="27.5" cy="15.6" r="1.65" fill={ink} />
        <rect x="39" y="14" width="43" height="3" rx="1.5" fill="#dcefe7" />
        <rect x="23" y="28" width="25" height="26" rx="2" fill="#b7dcd3" />
        <circle cx="40" cy="35" r="5" fill="#ffc156" />
        <path d="M23 45l10-10 15 17v2H23Z" fill={pine} />
        <path d="M28 54l14-13 6 4v9" fill="#77a076" />
        <path d="M54 30h25m-25 6h19m-19 6h25m-25 6h12" stroke="#65988b" strokeWidth="2.8" />
      </g>
      <path d="M84 51l15 13" stroke={ink} strokeWidth="9" />
      <path d="M85 51l14 13" stroke="#e89938" strokeWidth="5.4" />
      <circle cx="74" cy="42" r="16.8" fill={gold} stroke={ink} strokeWidth="2.2" />
      <circle cx="74" cy="42" r="12.6" fill="#e4f4ee" stroke={ink} strokeWidth="1.3" />
      <path d="M65 40q1-5 7-7" stroke="white" strokeWidth="3.3" fill="none" />
      <path d="M69 42h10m-9 5h6" stroke={pine} strokeWidth="2.5" />
      <path
        d="M8 26l-4-1m4-5-3-4m7 1-1-5M99 31l4-2m-6-4 2-4"
        fill="none"
        stroke="#cb8536"
        strokeWidth="2"
      />
    </>
  )
}

function House() {
  return (
    <>
      <circle cx="86" cy="24" r="15" fill="#ffdb83" />
      <path d="M8 67V51C8 37 19 32 23 47q5-10 10 6l66-7q9-5 10 11v10z" fill="#7eaa7b" />
      <path d="M9 67q-6-15 6-17 7-1 9 7l65-2q8-12 13-2 13-3 10 14z" fill={pine} />
      <path d="M29 15h58v52H29Z" fill="#f6c885" stroke={ink} />
      <path d="M76 15h11v52H76z" fill="#e8a36b" />
      <path d="M26 18l6-9h52l6 9z" fill={terra} stroke={ink} />
      <path d="M28 20h60M33 44h50" stroke="#ad5030" />
      <path d="M51 8h14V3l8 2-8 3V3" fill={terra} stroke="#985535" strokeWidth="1.35" />
      {[0, 1, 2, 3].map((i) => (
        <g key={i} transform={'translate(' + (35 + i * 13) + ' 25)'}>
          <path d="M0 13V3q3.6-5 7 0v10Z" fill={ink} stroke={paper} strokeWidth="2.5" />
          <path d="M1 4h5v7H1z" fill="#73a6a3" />
          <path d="M-1 13h9" stroke={pine} strokeWidth="2.6" />
        </g>
      ))}
      <path d="M49 67V54q9-9 18 0v13Z" fill={ink} stroke={paper} strokeWidth="3" />
      <path d="M34 53h9v9h-9zM73 53h9v9h-9z" fill={pine} stroke={paper} />
      <path d="M34 43h48l4 8H30z" fill={paper} stroke={ink} strokeWidth="1.4" />
      {[0, 1, 2, 3, 4].map((i) => (
        <path
          key={i}
          d={'M' + (34 + i * 10.6) + ' 43h5.6l' + (i - 2) * 1.5 + ' 8q-3.2 4-6.5 0Z'}
          fill={terra}
        />
      ))}
      <rect x="15" y="19" width="18" height="24" rx="3" fill={pine} stroke={ink} />
      <path d="M20 24v14m8-14v14m-8-7h8" fill="none" stroke={paper} strokeWidth="3" />
      <path d="M8 67h103" stroke={ink} strokeWidth="2" />
      <path d="M96 61V38m-5 0h10l-2-9h-6z" fill={gold} stroke={ink} />
    </>
  )
}
function Wallet() {
  return (
    <>
      <g transform="rotate(6 56 44)" stroke={ink}>
        <rect x="17" y="22" width="76" height="43" rx="7" fill="#99502c" />
        <g transform="rotate(-26 54 38)">
          <path d="M28 15h57v34H28z" fill="#8ac3a7" />
          <path d="M33 19h48v25H33z" fill="#c4e3c6" strokeWidth="1.3" />
          <circle cx="57" cy="31" r="9" fill="#5eab8d" stroke="none" />
        </g>
        <g transform="rotate(-5 57 30)">
          <path d="M29 12h59v34H29z" fill="#8ac3a7" />
          <path
            d="M35 16h47q0 5 4 6v14q-4 0-4 5H35q0-4-4-5V22q4 0 4-6"
            fill="#c4e3c6"
            stroke="#488468"
            strokeWidth="1.3"
          />
          <circle cx="58" cy="29" r="9" fill="#5eab8d" stroke="none" />
          <path d="M39 22h5m29 0h5" stroke="#488468" strokeWidth="2" />
        </g>
        <path
          d="M17 29q1 5 8 5h65q5 0 5 6v22q0 5-6 5H25q-8 0-8-7z"
          fill="#d87a3f"
          strokeWidth="2"
        />
        <path
          d="M22 39h65v23H22z"
          stroke="#ffe3a6"
          fill="none"
          strokeDasharray="2 3"
          strokeWidth="1.3"
        />
        <rect x="72" y="42" width="27" height="15" rx="5" fill="#f4ac5b" />
        <circle cx="80" cy="49.5" r="3" fill="#ffe5a2" strokeWidth="1.3" />
      </g>
      <circle cx="27" cy="54" r="15" fill={gold} stroke={ink} />
      <circle cx="27" cy="54" r="11.5" fill="#ffd974" stroke="#e59732" strokeWidth="1.4" />
      <path
        d="M31 48a7 7 0 1 0 0 12m-11-8h9m-9 4h8"
        fill="none"
        stroke="#9e541e"
        strokeWidth="2.1"
      />
      <path d="M103 30l6-5m-4 11 7-1m-14-12 1-7" fill="none" stroke="#cc8129" strokeWidth="2.5" />
    </>
  )
}
function Train() {
  return (
    <>
      <path d="M6 64h100l-52-36-18 16-14-8Z" fill="#c0d6b1" />
      <path d="M2 61l78-24 35 21v6H2Z" fill="#75a282" />
      <path d="M18 67h86m-95 5h93" stroke={ink} />
      <path d="M56 19l7-8-7-7H40" stroke={ink} fill="none" />
      <circle cx="35" cy="62" r="5" fill={ink} />
      <circle cx="78" cy="62" r="5" fill={ink} />
      <path d="M17 59V19h52q13 0 27 25l6 10q4 7-6 7H17z" fill={paper} stroke={ink} />
      <path d="M17 46h80l5 9H17Z" fill="#e2a134" />
      <path d="M20 18h52l8 4H17Z" fill={pine} stroke={ink} />
      <path d="M65 26h14q3 0 13 15H66z" fill={pine} stroke={ink} />
      {[0, 1, 2].map((i) => (
        <rect
          key={i}
          x={24 + i * 13}
          y="28"
          width="8"
          height="12"
          rx="2"
          fill="#94c5bb"
          stroke={ink}
        />
      ))}
      <path d="M4 30h8M2 39h10m-6 9h6" stroke="#527769" />
    </>
  )
}
function Receipt() {
  return (
    <>
      <g transform="rotate(7 60 35)">
        <path d="M30 13h57v57l-8-4-6 4-7-4-7 4-7-4-7 4-7-4-8 4z" fill="#f1bd6b" />
        <path d="M25 7h58v58l-7-4-7 4-7-4-7 4-7-4-8 4-7-4-8 4z" fill={paper} stroke={ink} />
        <path
          d="M35 16h21m-21 8h38m-38 8h19m13 0h6m-38 6h19m13 0h6"
          stroke="#6b9688"
          strokeWidth="2.6"
        />
        <path d="M35 47h38" stroke={pine} strokeDasharray="2 3" />
        <path d="M35 53h25" stroke="#cc7240" strokeWidth="3" />
      </g>
      <circle cx="82" cy="52" r="16" fill="#f4bd56" stroke={ink} />
      <path d="M82 42v10l6 3" stroke={ink} strokeWidth="2.6" fill="none" />
    </>
  )
}
const drawings = { page: Page, hotel: House, wallet: Wallet, train: Train, receipt: Receipt }
export default function StoryArt({ name }) {
  const Drawing = drawings[name]
  return (
    <svg
      className="story-art"
      viewBox="0 0 116 78"
      fill="none"
      aria-hidden="true"
      strokeWidth="1.8"
      strokeLinecap="round"
      strokeLinejoin="round"
    >
      <ellipse cx="58" cy="68" rx="51" ry="5.2" fill="#405a45" opacity=".12" />
      <Drawing />
    </svg>
  )
}
