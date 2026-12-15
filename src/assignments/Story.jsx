import React from 'react'
import { ArrowRight, Check, ChevronRight, LockKeyhole, MessagesSquare, Award } from 'lucide-react'
import { assignment } from '../../supabase/functions/learn/assignments/journal.mjs'
import { Portrait } from './CastArt'
import { Film } from './Film'
import { base } from '../client'
import Journey from './Journey'
import { money } from './payFormat.mjs'

const { people, scenes } = assignment

export function StoryHeader({
  index,
  sample,
  open,
  position,
  choose,
  contact: chosen,
  selectContact,
  fresh,
  obscured,
}) {
  const scene = scenes[index]
  if (index !== 0) {
    const prior = scenes[index - 1]
    const setting = { demo: 'by-the-door', change: 'north-pier' }[scene.id] ?? 'office'
    const person = people[scene.author]
    const end = position === scenes.length && index === scenes.length - 1
    return (
      <section className="story-opening later-episode" aria-label={scene.episode.title}>
        <div className="episode-scene">
          <img className="key-art" alt="" src={base + 'films/' + setting + '.webp'} />
          <div className="story-caption">
            <div className="case-kicker">
              <span aria-hidden="true">✦</span> {assignment.title}
              <i /> Episode {index + 1}
            </div>
            <h1>{scene.episode.title}</h1>
            <button
              className="achievement-tag"
              onClick={() => choose(index - 1)}
              aria-label={'Revisit episode ' + index + ' · ' + prior.episode.achievement}
            >
              <Award aria-hidden="true" /> {prior.episode.achievement} · +{money(prior.episode.pay)}{' '}
              <ChevronRight aria-hidden="true" />
            </button>
          </div>
          <div className="next-voice">
            <b>{person.name}</b>
            <p>
              {end
                ? '“If Nadia called again tonight, what could you promise her?”'
                : scene.episode.quote}
            </p>
          </div>
          <Portrait person={scene.author} large />
        </div>
      </section>
    )
  }
  const contact = chosen ?? 'maya'
  const person = people[contact]
  const canTalk = position === 0 && !sample
  const start = (id) => open('start', fresh ? { contact: id } : undefined)
  return (
    <section className="story-opening prologue" aria-label="Meet Northstar">
      <Film
        fresh={fresh}
        obscured={obscured}
        onAnswer={
          canTalk
            ? () => {
                selectContact('maya')
                start('maya')
              }
            : null
        }
      />
      <div className="meet-cast" role="group" aria-label="Meet the cast">
        <h2>Meet the cast</h2>
        {Object.entries(people).map(([id, member]) => (
          <button
            key={id}
            aria-pressed={contact === id}
            onClick={() => selectContact(id)}
            aria-label={member.name + ' · ' + member.title}
          >
            <Portrait person={id} />
            <span>
              <b>
                {member.name.split(' ')[0]}
                <span> {member.name.split(' ').slice(1).join(' ')}</span>
              </b>
              <small>{member.title}</small>
            </span>
            <MessagesSquare aria-hidden="true" />
          </button>
        ))}
      </div>
      <div className="cast-line" aria-live="polite" aria-atomic="true">
        <div>
          <b>
            {person.name}
            <span> · {person.title}</span>
          </b>
          <p>{person.quote}</p>
        </div>
        {canTalk && (
          <button className="link" onClick={() => start(contact)}>
            {fresh ? 'Talk to ' + person.name.split(' ')[0] + ' in your AI' : 'Resume conversation'}{' '}
            <ArrowRight aria-hidden="true" />
          </button>
        )}
      </div>
    </section>
  )
}

export function StoryProgress({ index, onPick, position, sample }) {
  const complete = position === scenes.length
  const active = sample ? index : Math.min(position, scenes.length - 1)
  const locked = scenes.length - active - 1
  return (
    <section className="episode-list" aria-label="Story progress">
      <h3>
        {sample ? 'Nora’s story' : 'Your story'}{' '}
        <small>{complete ? 'Complete' : 'Episode ' + (active + 1) + ' of ' + scenes.length}</small>
      </h3>
      <Journey position={position} previewIndex={sample ? index : undefined} />
      {scenes.slice(0, active + 1).map((s, i) => {
        const past = i < position
        const selected = i === index
        const Item = selected ? 'div' : 'button'
        return (
          <Item
            key={s.id}
            className="episode-row"
            aria-current={selected ? 'page' : undefined}
            onClick={selected ? undefined : () => onPick(i)}
          >
            <span className={past ? 'earned-icon' : 'episode-number'}>
              {past ? <Check aria-label="Complete" /> : i + 1}
            </span>
            <span>
              <strong>{s.episode.title}</strong>
              {past ? (
                <small>
                  <Award />
                  {s.episode.achievement}
                </small>
              ) : (
                <span className="episode-goal">{s.episode.goal}</span>
              )}
            </span>
            {!selected && <ChevronRight />}
          </Item>
        )
      })}
      {locked > 0 && !sample && (
        <p className="next-opening">
          <LockKeyhole aria-hidden="true" />
          <span>
            Save your decision with your AI or bring back a recap to unlock episode {active + 2}.
          </span>
        </p>
      )}
    </section>
  )
}
