import React, { useState } from 'react'
import { ArrowRight, Hammer, Lightbulb, Search, PanelsTopLeft } from 'lucide-react'
import {
  assignment,
  levels,
  mastery,
  skills,
} from '../../supabase/functions/learn/assignments/journal.mjs'
import './skill-history.css'

const icons = { use: Hammer, understand: Lightbulb, diagnose: Search, design: PanelsTopLeft }
const label = (key) => key[0].toUpperCase() + key.slice(1)

function Level({ level }) {
  const Icon = icons[level]
  return (
    <span className={'level-label ' + level}>
      <Icon aria-hidden="true" />
      <span>{label(level)}</span>
    </span>
  )
}

// An empty cell means only that the learner did not record an observation there.
// Multiple attempts in an episode stay visible under its strongest observation.
export default function SkillHistory({ history, choose }) {
  const skillsSeen = Object.keys(mastery(history))
  const events = history.flatMap((n) =>
    (n.evidence ?? []).map((o) => ({ ...o, message: n.message })),
  )
  const episodes = assignment.scenes.filter((s) => history.some((n) => n.message === s.id))
  const cells = episodes.map((s) => mastery(history.filter((n) => n.message === s.id)))
  const [selected, pick] = useState(null)
  const focused =
    events.find((o) => o.skill === selected?.skill && o.message === selected?.message) ??
    events.at(-1)
  const episodeIndex = episodes.findIndex((s) => s.id === focused.message)
  const observations = events.filter(
    (o) => o.skill === focused.skill && o.message === focused.message,
  )
  return (
    <section className="evidence-history" aria-label="Skill progress by episode">
      <div className="history-legend">
        {Object.keys(levels).map((level) => (
          <Level level={level} key={level} />
        ))}
      </div>
      <table aria-label="Skill history by episode">
        <thead>
          <tr>
            <th scope="col">Skill</th>
            {episodes.map((s, i) => (
              <th scope="col" key={s.id} title={s.episode.title}>
                <span>Episode </span>
                {i + 1}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {skillsSeen.map((skill) => (
            <tr key={skill}>
              <th scope="row">{skills[skill].title}</th>
              {cells.map((bySkill, i) => {
                const cell = bySkill[skill]
                return (
                  <td key={episodes[i].id}>
                    {cell ? (
                      <button
                        onClick={() => pick(cell)}
                        aria-label={
                          skills[skill].title + ', episode ' + (i + 1) + ', ' + label(cell.level)
                        }
                        aria-pressed={
                          cell.skill === focused.skill && cell.message === focused.message
                        }
                      >
                        <Level level={cell.level} />
                      </button>
                    ) : (
                      <span className="no-evidence" aria-label="No observation">
                        ·
                      </span>
                    )}
                  </td>
                )
              })}
            </tr>
          ))}
        </tbody>
      </table>
      <div className="episode-evidence" aria-live="polite">
        <span className="case-kicker">
          Episode {episodeIndex + 1} · {episodes[episodeIndex].episode.title}
        </span>
        <h3>{skills[focused.skill].title}</h3>
        {observations.map((o, i) => (
          <div key={i}>
            <b>
              {label(o.level)} · {o.support === 'guided' ? 'With help' : 'Independent'}
            </b>
            <p>{o.observation}</p>
          </div>
        ))}
        <button className="link" onClick={() => choose(episodeIndex)}>
          Revisit episode {episodeIndex + 1}
          <ArrowRight />
        </button>
      </div>
    </section>
  )
}
