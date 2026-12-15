import React, { useState } from 'react'
import {
  ChevronRight,
  ArrowRight,
  ArrowUpRight,
  BookOpen,
  MessagesSquare,
  FileText,
  BedDouble,
  Moon,
  KeyRound,
  Clock3,
  UsersRound,
  AudioLines,
} from 'lucide-react'
import {
  room,
  draft,
  pages,
  pilot,
  rollout,
} from '../../supabase/functions/learn/assignments/facts.mjs'
import { MorningFilm } from './Film'
import './evidence.css'

function Records({ show }) {
  return (
    <figure
      className="room-records"
      aria-label={'Two records for ' + room.site + ' Room ' + room.number}
    >
      <figcaption>
        {room.site} <span>Room {room.number}</span>
      </figcaption>
      <div>
        <button
          onClick={() => show('listing', 3)}
          aria-label={'Room list ' + room.listed + ' · Available · View source'}
        >
          <span>
            <BedDouble /> Room list <time>{room.listed}</time>
          </span>
          <strong>
            Available <ArrowUpRight />
          </strong>
          <small>One room · Sleeps {room.beds}</small>
        </button>
        <button
          onClick={() => show('hold', 3)}
          aria-label={'Night desk ' + room.held + ' · On hold · View source'}
        >
          <span>
            <Moon /> Night desk <time>{room.held}</time>
          </span>
          <strong>
            On hold <ArrowUpRight />
          </strong>
          <small>
            Held for <b>—</b>
          </small>
        </button>
      </div>
      <blockquote className="desk-draft" aria-label="Unsent draft from Northstar AI">
        <div className="draft-caption">
          <span>
            <AudioLines aria-hidden="true" /> Northstar AI
          </span>
          <small>Draft · Not sent</small>
        </div>
        <p>“{draft}”</p>
      </blockquote>
      <button className="link" onClick={() => show('constraints', 2)}>
        Read the notes from North Pier <ArrowRight />
      </button>
    </figure>
  )
}
function Requests({ show, item }) {
  const lines = item.files.find((f) => f.id === 'requests').lines
  return (
    <figure className="night-requests" aria-label="Overnight requests">
      {[KeyRound, UsersRound, Clock3].map((Icon, i) => {
        const [name, message] = lines[i].split(' · ')
        return (
          <button key={name} onClick={() => show('requests', i)}>
            <Icon className="request-icon" aria-hidden="true" />
            <span>
              <b>{name}</b>
              {message}
            </span>
            <ChevronRight aria-hidden="true" />
          </button>
        )
      })}
    </figure>
  )
}

function SearchTrace({ show }) {
  return (
    <figure className="evidence-sheet" aria-label="Results from Northstar’s old help desk">
      <figcaption>
        “Harbor House, room 6”<small>Match score</small>
      </figcaption>
      <div className="rankings">
        {pages.map(({ id, claim, score, status, name }, i) => (
          <button key={id} onClick={() => show('versions', i)}>
            <span className="rank-file">
              <FileText />
              {id}
            </span>
            <span className="rank-title">
              {name}
              <small>{status}</small>
            </span>
            <strong>{claim}</strong>
            <span className="rank-score">
              <span>
                <i style={{ width: score * 100 + '%' }} />
              </span>
              {score.toFixed(2)}
            </span>
            <ChevronRight />
          </button>
        ))}
      </div>
      <button className="link" onClick={() => show('trace')}>
        <BookOpen />
        Open the original trace <ArrowRight />
      </button>
    </figure>
  )
}

function PolicyFork({ show }) {
  return (
    <figure className="policy-fork" aria-label="One question, two verified cases">
      <figcaption>
        <MessagesSquare />
        Room {rollout.room} · “Are they expecting us?”
      </figcaption>
      <svg
        className="fork-lines"
        aria-hidden="true"
        viewBox="0 0 500 48"
        preserveAspectRatio="none"
        fill="none"
        stroke="#5f8d7a"
        strokeWidth="1.6"
      >
        <path
          d="M250 0v8q0 13-14 13H139q-14 0-14 14v13m125-40q0 13 14 13h97q14 0 14 14v13"
          vectorEffect="non-scaling-stroke"
          strokeDasharray="4 3"
        />
      </svg>
      <div>
        {rollout.rules.map((r, i) => (
          <button key={r.id} onClick={() => show('change', i)}>
            <span>
              <FileText />
              {r.id} <ArrowUpRight />
            </span>
            <b>{r.group}</b>
            <strong>{r.claim}</strong>
          </button>
        ))}
      </div>
    </figure>
  )
}
export function CaseVisual({ item, open, obscured }) {
  const show = (id, line) =>
    open('file', { ...item.files.find((f) => f.id === id), highlight: line })
  const [first, ...rest] = item.body
  const Visual = { brief: Records, incident: SearchTrace, decision: Pilot, change: PolicyFork }[
    item.id
  ]
  return (
    <>
      <p>{first}</p>
      {item.id === 'demo' ? (
        <MorningFilm obscured={obscured} />
      ) : (
        Visual && <Visual item={item} show={show} />
      )}
      {rest.map((line) => (
        <p key={line}>{line}</p>
      ))}
      {item.id === 'demo' && <Requests item={item} show={show} />}
    </>
  )
}

const outcomes = ['correct', 'wrong', 'referred']
function Outcomes({ desk }) {
  return (
    <svg viewBox="0 0 240 60" aria-hidden="true" className="outcome-grid">
      {Array.from({ length: pilot.requests }, (_, n) => {
        const group =
          n < desk.correct ? 'correct' : n < desk.correct + desk.wrong ? 'wrong' : 'referred'
        const x = (n % 20) * 12 + 6,
          y = Math.floor(n / 20) * 12 + 6
        if (group === 'wrong')
          return (
            <path
              key={n}
              strokeWidth="2.8"
              strokeLinecap="round"
              stroke="currentColor"
              d={'M' + (x - 3.1) + ' ' + (y - 3.1) + 'l6.2 6.2m0-6.2-6.2 6.2'}
              className={group}
            />
          )
        if (group === 'referred')
          return (
            <rect
              key={n}
              x={x - 4.4}
              y={y - 4.4}
              width="8.8"
              height="8.8"
              rx="1.8"
              fill="currentColor"
              className={group}
            />
          )
        return <circle key={n} cx={x} cy={y} r="4.4" className={group} fill="currentColor" />
      })}
    </svg>
  )
}
function Reviews({ desk }) {
  const length = Math.max(pilot.capacity, ...pilot.desks.map((d) => d.referred))
  return (
    <div className="slot-display">
      <div className="slots" aria-hidden="true">
        {Array.from({ length }, (_, i) => (
          <i
            key={i}
            className={
              i < desk.referred
                ? i < pilot.capacity
                  ? 'filled'
                  : 'over'
                : i < pilot.capacity
                  ? 'free'
                  : ''
            }
          />
        ))}
        <span style={{ left: (pilot.capacity / length) * 100 + '%' }} />
      </div>
      <p>
        <b>{desk.referred}</b> referrals · {Math.abs(desk.referred - pilot.capacity)}{' '}
        {desk.referred > pilot.capacity ? 'over capacity' : 'slots left'}
      </p>
    </div>
  )
}
function Pilot({ show }) {
  const [capacity, toggle] = useState(false)
  return (
    <figure className="evidence-sheet pilot" aria-label="Pilot outcomes for both desks">
      <figcaption>
        {pilot.requests} requests{' '}
        <div className="chart-switch" role="group" aria-label="Compare proposals by">
          <button aria-pressed={!capacity} onClick={() => toggle(false)}>
            Outcomes
          </button>
          <button aria-pressed={capacity} onClick={() => toggle(true)}>
            Review slots
          </button>
        </div>
      </figcaption>
      {capacity ? (
        <div className="capacity-view">
          <p>
            The team can review <strong>{pilot.capacity} requests</strong> a week.
          </p>
          {pilot.desks.map((desk) => (
            <div key={desk.name}>
              <b>{desk.name}</b>
              <Reviews desk={desk} />
            </div>
          ))}
        </div>
      ) : (
        <div className="comparison">
          {pilot.desks.map((desk, i) => (
            <button key={desk.name} className="desk" onClick={() => show('pilot', i + 1)}>
              <b>
                {desk.name} <ArrowUpRight />
              </b>
              <Outcomes desk={desk} />
              <span className="outcome-labels">
                {outcomes.map((key) => (
                  <span key={key}>
                    <i className={key} />
                    <b>{desk[key]}</b> {key}
                  </span>
                ))}
              </span>
            </button>
          ))}
        </div>
      )}
      <div className="desk-costs">
        A correction takes <b>{pilot.correctionMinutes} min</b>. A review takes{' '}
        <b>{pilot.reviewMinutes} min</b>.
      </div>
    </figure>
  )
}
