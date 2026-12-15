import React, { useState } from 'react'
import {
  ArrowLeft,
  ArrowRight,
  Check,
  CheckCircle2,
  ChevronDown,
  Circle,
  Layers,
} from 'lucide-react'
import { finished } from '../supabase/functions/learn/learning.mjs'
import './levels.css'

export function levelsFor(course, ids, progress) {
  const groups = new Map()
  for (const id of ids) {
    const key = course.lessons[id].chapter
    if (!groups.has(key)) groups.set(key, [])
    groups.get(key).push(id)
  }
  return Array.from(groups, ([key, items], i) => {
    const remaining = items.filter((k) => !finished(progress[k]))
    return {
      number: i + 1,
      title: course.chapters[key].title,
      total: items.length,
      done: items.length - remaining.length,
      start: remaining[0] ?? items[0],
      items,
    }
  })
}

export function Levels({
  course,
  levels,
  current,
  next,
  enter,
  back,
  count,
  total,
  pathName,
  progress,
}) {
  const [open, expand] = useState(null)
  return (
    <section className="wrap levels" aria-label="Course levels">
      <div className="spread levelsIntro">
        <div>
          <div className="eyebrow">
            <Layers /> {pathName} · {levels.length} {levels.length === 1 ? 'level' : 'levels'}
          </div>
          <h1>{course.title}</h1>
        </div>
        <button onClick={back}>
          <ArrowLeft /> Back to lesson
        </button>
      </div>
      <div className="overall">
        <span>
          <strong>
            {count} of {total}
          </strong>{' '}
          steps complete
        </span>
        <progress value={count} max={total} aria-label="Overall completion" />
        <strong>{Math.round((100 * count) / total)}%</strong>
      </div>
      <div className="box levelSheet">
        <table aria-label="Level progress">
          <thead>
            <tr>
              <th scope="col">Level</th>
              <th scope="col">Topic</th>
              <th scope="col">Progress</th>
              <th scope="col">
                <span>Next lesson</span>
              </th>
            </tr>
          </thead>
          {levels.map((level) => {
            const { number, title, done, total, start, items } = level
            const complete = done === total
            const active = current === level
            const expanded = open === number
            const destination = active ? next : start
            const action = complete ? 'Review level' : course.lessons[destination].title
            return (
              <tbody key={number}>
                <tr className="levelRow" aria-current={active ? 'step' : undefined}>
                  <td>
                    <span className={'levelIndex' + (complete ? ' complete' : '')}>
                      {complete ? <Check /> : String(number).padStart(2, '0')}
                    </span>
                  </td>
                  <th scope="row">
                    <button
                      className="topic"
                      aria-expanded={expanded}
                      aria-controls={'lessons-' + number}
                      onClick={() => expand(expanded ? null : number)}
                    >
                      <span>{title}</span>
                      <ChevronDown />
                    </button>
                  </th>
                  <td>
                    <div className="levelCount">
                      <progress value={done} max={total} aria-label={title + ' progress'} />
                      <span>{complete ? 'Complete' : done + ' / ' + total}</span>
                    </div>
                  </td>
                  <td>
                    <button
                      className="nextTopic"
                      onClick={() => enter(destination)}
                      aria-label={
                        (complete ? 'Review level from ' : 'Open ') +
                        course.lessons[destination].title
                      }
                    >
                      <span>{action}</span>
                      <ArrowRight />
                    </button>
                  </td>
                </tr>
                <tr id={'lessons-' + number} hidden={!expanded} className="levelDetail">
                  <td colSpan={4}>
                    {expanded && (
                      <div className="levelLessons">
                        {items.map((id) => {
                          const done = finished(progress[id])
                          return (
                            <button key={id} onClick={() => enter(id)}>
                              {done ? (
                                <CheckCircle2 className="checked" aria-label="Completed" />
                              ) : (
                                <Circle />
                              )}
                              {course.lessons[id].title}
                            </button>
                          )
                        })}
                      </div>
                    )}
                  </td>
                </tr>
              </tbody>
            )
          })}
        </table>
      </div>
    </section>
  )
}
