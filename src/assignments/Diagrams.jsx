import React, { useState } from 'react'
import { ArrowRight, FileText, ScrollText, MessageSquare, Send } from 'lucide-react'
import { pages, queryVector } from '../../supabase/functions/learn/assignments/facts.mjs'
import './diagrams.css'

const point = ([x, y]) => [24 + 20 * x, 196 - 20 * y]
function Vector({ to, tone }) {
  const [x, y] = point(to)
  const degrees = (-Math.atan2(to[1], to[0]) * 180) / Math.PI
  return (
    <g fill={tone} stroke={tone}>
      <path d={'M24 196L' + x + ' ' + y} strokeWidth="3.4" strokeLinecap="round" />
      <path
        transform={'translate(' + x + ' ' + y + ') rotate(' + degrees + ')'}
        d="M2 0L-10 -5L-8 0L-10 5Z"
        strokeLinejoin="round"
      />
    </g>
  )
}
const references = pages.filter((p) => p.vector)
export function VectorView() {
  const [active, select] = useState(0)
  const page = references[active]
  const [x, y] = point(page.vector)
  const angle = (Math.acos(page.score) * 180) / Math.PI
  return (
    <figure className="vector-view" aria-label="Compare the directions of two document matches">
      <div className="vector-grid">
        <svg
          role="img"
          aria-label={
            'The query points to (' +
            queryVector +
            '). ' +
            page.id +
            ' points to (' +
            page.vector +
            '). The angle between them is ' +
            Number(angle.toFixed(1)) +
            ' degrees.'
          }
          viewBox="0 0 220 220"
        >
          {Array.from({ length: 10 }, (_, i) => (
            <g key={i} stroke="#dfe8df" strokeWidth="1">
              <path d={'M24 ' + (196 - i * 20) + 'h180M' + (24 + 20 * i) + ' 16v180'} />
              {i % 2 === 0 && (
                <g stroke="none" fill="#657b70" fontSize="12" textAnchor="middle">
                  <text x={24 + 20 * i} y="213">
                    {i}
                  </text>
                  {i > 0 && (
                    <text x="11" y={200 - 20 * i}>
                      {i}
                    </text>
                  )}
                </g>
              )}
            </g>
          ))}
          <path d="M24 11V196H209" fill="none" stroke="#799889" strokeWidth="1.6" />
          {active === 1 && <path d="M24 196L69 136A75 75 0 0 1 84 151Z" fill="#f4d699" />}
          <path
            d={'M24 ' + y + 'H' + x + 'V196'}
            stroke="#bc7648"
            strokeDasharray="3 4"
            fill="none"
            strokeWidth="1.2"
          />
          <Vector to={page.vector} tone="#c35c27" />
          <Vector to={queryVector} tone="#15624f" />
          <g
            fontSize="13.5"
            fontWeight="670"
            stroke="#fbfcf7"
            paintOrder="stroke"
            strokeWidth="5"
            strokeLinejoin="round"
          >
            <text x="77" y="106" textAnchor="end" fill="#155b47">
              Query
            </text>
            <text x={x + 8} y={y} fill="#a1461c">
              {page.id}
            </text>
          </g>
        </svg>
      </div>
      <figcaption>
        <b>Direction of a match</b>
        <div className="vector-switch" role="group" aria-label="Compare with the query">
          {references.map((p, i) => (
            <button key={p.id} aria-pressed={i === active} onClick={() => select(i)}>
              {p.id}
            </button>
          ))}
        </div>
        <div className="vector-key">
          <span>Query</span>
          <b>({queryVector.join(', ')})</b>
        </div>
        <div className="vector-key source-key">
          <span>{page.id}</span>
          <b>({page.vector.join(', ')})</b>
        </div>
        <div aria-live="polite" className="vector-stats">
          <div>
            <small>Angle</small>
            <strong>{Number(angle.toFixed(1))}°</strong>
          </div>
          <div>
            <small>Cosine</small>
            <strong>{page.score.toFixed(2)}</strong>
          </div>
        </div>
        <small>Illustrative coordinates</small>
      </figcaption>
    </figure>
  )
}

export function Replay() {
  const steps = [
    [FileText, 'Search', pages[1].claim],
    [ScrollText, 'Text sent', '?'],
    [MessageSquare, 'Draft', '?'],
    [Send, 'Reply', 'Go'],
  ]
  return (
    <figure className="replay-flow" aria-label="The second help desk reply">
      <figcaption>Same citation · {pages[1].id}</figcaption>
      <div>
        {steps.map(([Icon, label, value], i) => (
          <div key={label} className={value === '?' ? 'unknown' : ''}>
            <Icon />
            <strong>{value}</strong>
            <small>{label}</small>
            {i < steps.length - 1 && <ArrowRight className="pipe-arrow" />}
          </div>
        ))}
      </div>
    </figure>
  )
}
