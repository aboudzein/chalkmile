import React from 'react'
import {
  conceptSketches,
  pilot,
  room,
  pages,
  queryVector,
} from '../../supabase/functions/learn/assignments/facts.mjs'

const green = '#236855',
  rust = '#aa471f',
  orange = '#ed9b4b',
  grey = '#6e8c7e'
function Caption({ x = 110, y, color = green, anchor = 'middle', children, bold }) {
  return (
    <text
      x={x}
      y={y}
      fontSize={bold ? 15 : 13}
      fontWeight={bold ? 700 : 560}
      fill={color}
      textAnchor={anchor}
    >
      {children}
    </text>
  )
}
function Beds() {
  return (
    <>
      {[0, 1].map((i) => (
        <g key={i} transform={'translate(' + i * 108 + ' 0)'}>
          {i === 1 && (
            <rect x="8" y="13" width="95" height="43" rx="8" fill="#e0efe3" stroke={green} />
          )}
          {[0, 1, 2].map((n) => (
            <g key={n} transform={'translate(' + (13 + n * 30) + ' 17)'}>
              {!i && <rect width="25" height="34" rx="6" fill="#fae2c9" stroke={rust} />}
              <rect x="6" y="6" width="13" height="23" rx="3" fill={i ? green : rust} />
              <rect x="8" y="8" width="9" height="6" rx="2" fill="#fff" />
            </g>
          ))}
          <Caption x={56} y={79} color={i ? green : rust}>
            {i ? 'One room' : 'Three rooms'}
          </Caption>
        </g>
      ))}
    </>
  )
}
function Confirmation() {
  return (
    <>
      <Caption y={21} bold>
        Confirmation
      </Caption>
      <path
        d="M110 29V43H39V52 M110 43H181V52 M110 43V52"
        fill="none"
        stroke={grey}
        strokeWidth="2"
      />
      {['Family', 'Room', 'Time'].map((name, i) => (
        <g key={name} transform={'translate(' + (9 + i * 71) + ' 52)'}>
          <rect width="60" height="30" fill="#e3efe5" rx="7" />
          <Caption x={30} y={20}>
            {name}
          </Caption>
        </g>
      ))}
    </>
  )
}
function Calendar({ event = false }) {
  const times = event ? [room.listed, room.held, room.now] : ['19:59', '20:00', '20:01']
  const labels = event ? ['List', 'Hold', 'Call'] : ['Before', 'Expiry', 'After']
  return (
    <>
      <path d="M33 46H187" stroke="#aac3b5" strokeWidth="2" />
      {times.map((time, i) => (
        <g key={time} transform={'translate(' + (33 + 77 * i) + ' 0)'}>
          <circle cy={46} r={i === 1 ? 8 : 5} fill={i === 1 ? orange : green} />
          <Caption x={0} y={28} bold={i === 1}>
            {time}
          </Caption>
          <Caption x={0} y={77} color={i === 1 ? rust : green}>
            {labels[i]}
          </Caption>
        </g>
      ))}
    </>
  )
}
function Cost() {
  const count = pilot.correctionMinutes / pilot.reviewMinutes
  return (
    <>
      <Caption x="18" y="22" anchor="start" color={rust}>
        1 correction
      </Caption>
      <Caption x="202" y="22" color={rust} anchor="end">
        {pilot.correctionMinutes} min
      </Caption>
      <rect x="18" y="28" width="184" height="12" rx="2.5" fill="#d67c47" />
      <Caption x="18" y="63" anchor="start">
        {count} reviews
      </Caption>
      <Caption x="202" y="63" anchor="end">
        {count * pilot.reviewMinutes} min
      </Caption>
      {Array.from({ length: count }, (_, i) => (
        <rect
          key={i}
          x={18 + (i * 186) / count}
          y="69"
          width={186 / count - 2}
          height="12"
          rx="2.5"
          fill={green}
        />
      ))}
    </>
  )
}
function Denominators() {
  const desk = pilot.desks[0]
  return (
    <>
      {[pilot.requests, desk.correct + desk.wrong].map((total, i) => (
        <g key={total} transform={'translate(' + i * 112 + ' 0)'}>
          <Caption x="54" y="28" bold>
            {desk.correct} / {total}
          </Caption>
          <rect x="11" y="38" width="86" height="12" rx="3" fill="#ccd9d1" />
          <rect x="11" y="38" width={(86 * desk.correct) / total} height="12" rx="3" fill={green} />
          <Caption x="54" y="71">
            {i ? 'Direct replies' : 'All requests'}
          </Caption>
        </g>
      ))}
    </>
  )
}
function Paths() {
  return (
    <>
      <path d="M22 13V77H102" stroke="#afc5b9" strokeWidth="1.4" />
      {[
        [pages[0].vector, rust],
        [pages[1].vector, '#4e79a0'],
        [queryVector, green],
      ].map(([[x, y], tone], i) => (
        <g key={tone}>
          <path d={'M22 77l' + 7.8 * x + ' ' + -7.8 * y} stroke={tone} strokeWidth="3" />
          <path
            transform={
              'translate(' +
              (22 + 7.8 * x) +
              ' ' +
              (77 - 7.8 * y) +
              ') rotate(' +
              (-Math.atan2(y, x) * 180) / Math.PI +
              ')'
            }
            d="M2 0L-7-4V4Z"
            fill={tone}
          />
          <path d={'M115 ' + (23 + i * 23) + 'h14'} stroke={tone} strokeWidth="3" />
          <Caption x="136" y={27 + i * 23} anchor="start" color={tone}>
            {i === 2 ? 'Query' : pages[i].id}
          </Caption>
        </g>
      ))}
    </>
  )
}
function BrokenLink() {
  return (
    <>
      <path d="M31 36H183" stroke="#76978b" strokeWidth="2" strokeDasharray="3 4" />
      {[pages[1].claim, '?', '?', 'Go'].map((t, i) => (
        <g transform={'translate(' + (30 + i * 53) + ' 0)'} key={i}>
          <rect
            x={i === 0 || i === 3 ? -25 : -14}
            y="19"
            width={i === 0 || i === 3 ? 50 : 28}
            height="34"
            fill={i === 0 ? '#d9eae3' : i === 3 ? '#fae2c9' : '#fff'}
            rx="8"
            stroke={i === 0 ? '#a1c3ac' : i === 3 ? '#e0b18f' : '#c8d5cc'}
          />
          <Caption x="0" y="41" color={i === 3 ? rust : green} bold>
            {t}
          </Caption>
          <Caption x="0" y="74">
            {['Search', 'Text', 'Draft', 'Reply'][i]}
          </Caption>
        </g>
      ))}
    </>
  )
}
const sketches = {
  framing: Beds,
  evidence: Confirmation,
  testing: Calendar,
  applicability: Calendar,
  similarity: Paths,
  tracing: BrokenLink,
  measurement: Denominators,
  cost: Cost,
}
export default function ConceptSketch({ topic }) {
  const Drawing = sketches[topic]
  return Drawing ? (
    <svg
      role="img"
      aria-label={conceptSketches[topic]}
      viewBox="0 0 220 96"
      className="concept-sketch"
    >
      <Drawing event={topic === 'applicability'} />
    </svg>
  ) : null
}
