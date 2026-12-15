import React from 'react'
import { assignment } from '../../supabase/functions/learn/assignments/journal.mjs'

// One stop per message, aligned with the actual assignment journal.
// In the read-only journey the bus follows the message being previewed.
export default function Journey({ position, previewIndex }) {
  const count = assignment.scenes.length
  const current = previewIndex ?? Math.min(position, count - 1)
  const complete = previewIndex == null && position >= count
  const name = complete
    ? 'All ' + count + ' episodes complete'
    : 'Episode ' + (current + 1) + ' of ' + count
  const x = (n) => (count === 1 ? 160 : 25 + (270 * n) / (count - 1))
  return (
    <div className="route-map">
      <svg viewBox="0 0 320 72" role="img" aria-label={name} className="journey">
        <g stroke="none">
          <path fill="#cddfcf" d="M1 51q28-22 59-8t69-4q35-13 72 1t62-3q29-9 56 10v10H1Z" />
          {[29, 45, 78, 91, 101, 142, 161, 177, 201, 216, 233, 265, 296].map((p, i) => {
            const y = 31 + ((i * 5) % 13),
              w = 10 + (i % 3) * 3
            return (
              <g key={p} transform={'translate(' + p + ' ' + y + ')'}>
                <path
                  fill={i % 3 === 0 ? '#b4cdbb' : '#c1d6c5'}
                  d={'M0 ' + (57 - y) + 'V0l' + w / 2 + '-5L' + w + ' 0v' + (57 - y) + 'z'}
                />
                <path d="M3 3h2v4H3zM7 3h2v4H7zM3 10h2v4H3z" fill="#e3ecdf" />
              </g>
            )
          })}
          <path d="M0 56q29-15 56-5t71-3q20-11 61 1t85-4q18-4 47 9v4H0Z" fill="#a3c5ad" />
          {[9, 65, 127, 191, 248, 279, 311].map((p, i) => (
            <g transform={'translate(' + p + ' 54)'} key={p}>
              <ellipse
                cy={i % 2 ? -12 : -16}
                rx={i % 2 ? 4 : 5}
                ry={i % 2 ? 12 : 16}
                fill={i % 2 ? '#8cb39f' : '#7da68e'}
              />
              <path d="M0 2V-12" stroke="#688f7b" strokeWidth="1.2" />
            </g>
          ))}
        </g>
        <path d="M5 58H315" fill="none" stroke="#99b4a4" strokeWidth="2.5" strokeDasharray="3 4" />
        <path
          d={'M5 58H' + (complete ? 315 : x(current))}
          fill="none"
          stroke="#17644f"
          strokeWidth="3"
        />
        {assignment.scenes.map((m, i) => (
          <g key={m.id} transform={'translate(' + x(i) + ' 58)'}>
            <circle
              r={i === current && !complete ? 6 : 5}
              stroke={i <= current ? '#155b47' : '#83a592'}
              fill={complete || i < current ? '#155b47' : '#fffef8'}
              strokeWidth="2"
            />
            {complete || i < current ? (
              <path d="M-3 0l2 2 4-4" fill="none" stroke="#fff" strokeWidth="1.5" />
            ) : i === current ? (
              <circle r="3" fill="#efa524" />
            ) : null}
          </g>
        ))}
        <g
          className="bus-marker"
          style={{ transform: 'translateX(' + x(current) + 'px)' }}
          stroke="#244d40"
          strokeWidth="1.5"
          strokeLinecap="round"
          strokeLinejoin="round"
        >
          <rect x="-15" y="12" width="19" height="6" fill="#446075" rx="2" />
          <path d="M-19 20q0-4 5-4h27q5 0 5 5l1 20h-38z" fill="#fff8d5" />
          <path d="M-20 21q0-5 5-5h29q5 0 5 5z" fill="#183a54" />
          <path d="M-19 33h37l1 11h-38z" fill="#3d8289" />
          <path d="M-19 36h38" stroke="#ffbb56" />
          <path
            d="M-14 24h5v6h-5zM-5 24H0v6h-5zM4 24h5v6H4zM13 24h4v6h-4z"
            fill="#ffc165"
            strokeWidth="1.2"
          />
          <path d="M-20 44h40" strokeWidth="3" />
          <circle cx="-11" cy="46" r="3.8" fill="#1e3444" />
          <circle cx="11" cy="46" r="3.8" fill="#1e3444" />
          <circle cx="16" cy="38.5" r="2.2" fill="#fff9cb" strokeWidth="1" />
        </g>
      </svg>
    </div>
  )
}
