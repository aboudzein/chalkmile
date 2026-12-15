import React, { useEffect, useId, useRef, useState } from 'react'
import { Play, RotateCcw, FileText, ArrowRight, ArrowDown, X } from 'lucide-react'
import { base } from '../client'
import { videoUrl } from '../video'
import { assignment } from '../../supabase/functions/learn/assignments/journal.mjs'
import chapters from '../../film/the-last-bus/chapters.json'
import transcript from '../../film/the-last-bus/transcript.json'

const url = base + 'films/the-last-bus'
const reel = videoUrl('the-last-bus.mp4')
const mobileReel = videoUrl('the-last-bus-mobile.mp4')
const morning = videoUrl('by-the-door.mp4')
const engineerPoster = base + 'films/on-call-poster.webp'
const secondFilm = chapters[1]
function duration(seconds) {
  const whole = Math.round(seconds)
  return Math.floor(whole / 60) + ':' + String(whole % 60).padStart(2, '0')
}
const runningTime = duration(chapters.at(-1).end)
const engineerTime = duration(secondFilm.end - secondFilm.start)

export function Film({ onAnswer, fresh, obscured }) {
  const video = useRef(null)
  const stage = useRef(null)
  const watch = useRef(null)
  const ending = useRef(null)
  const [mode, setMode] = useState('cover')
  const [reading, setReading] = useState(false)
  const [error, setError] = useState(false)
  const [resume, setResume] = useState(false)
  const readingId = useId()
  const transcriptHeading = useRef(null)
  useEffect(() => {
    if (reading) {
      transcriptHeading.current?.focus({ preventScroll: true })
      transcriptHeading.current?.scrollIntoView({ block: 'center' })
    }
  }, [reading])
  const viewing = mode === 'playing'
  const ended = mode === 'end'
  // Starting or finishing a film is not an assignment event.
  useEffect(() => {
    if (obscured) video.current?.pause()
  }, [obscured])
  useEffect(() => {
    if (viewing) {
      video.current.focus({ preventScroll: true })
      stage.current.scrollIntoView({ block: 'nearest' })
    } else if (ended) {
      ending.current?.focus({ preventScroll: true })
    } else if (error) {
      watch.current?.focus({ preventScroll: true })
    }
  }, [viewing, ended, error])
  useEffect(() => {
    if (!viewing) return
    const player = video.current
    const frame = stage.current
    // Let the close button disappear with the native controls. A tap, mouse
    // movement, keyboard navigation or pause brings it back.
    let timeout
    function reveal() {
      frame.removeAttribute('data-idle')
      clearTimeout(timeout)
      if (!player.paused) {
        timeout = setTimeout(() => frame.setAttribute('data-idle', ''), 2400)
      }
    }
    const events = ['pointermove', 'pointerdown', 'keydown', 'focusin', 'playing', 'pause']
    for (const name of events) frame.addEventListener(name, reveal, true)
    reveal()
    return () => {
      clearTimeout(timeout)
      for (const name of events) frame.removeEventListener(name, reveal, true)
      frame.removeAttribute('data-idle')
    }
  }, [viewing])
  function play(from) {
    const el = video.current
    setError(false)
    setMode('playing')
    setReading(false)
    // Pick once on the first gesture. Rotating a phone must not restart a film.
    if (!el.hasAttribute('src')) {
      const small = window.matchMedia('(max-width: 720px)').matches
      el.src = small ? mobileReel : reel
    }
    if (el.error) el.load()
    // Before metadata arrives, currentTime sets the media's default start position.
    // Keep play() in the original gesture, including a first visit straight to On Call.
    if (from != null || ended || el.ended) el.currentTime = from ?? 0
    el.play().catch((e) => {
      if (e.name !== 'AbortError') {
        setError(true)
        setMode('cover')
      }
    })
  }
  function back() {
    video.current.pause()
    setResume(video.current.currentTime > 0)
    setMode('cover')
    requestAnimationFrame(() => watch.current?.focus({ preventScroll: true }))
  }
  function records() {
    const target = document.getElementById('case-message')
    target?.focus({ preventScroll: true })
    target?.scrollIntoView({ block: 'start' })
  }
  return (
    <>
      <div ref={stage} className={'film-stage film-' + mode}>
        <video
          ref={video}
          preload="none"
          crossOrigin="anonymous"
          controls={viewing}
          playsInline
          aria-label="The Last Bus and On Call, two fictional short films"
          aria-hidden={!viewing}
          tabIndex={viewing ? 0 : -1}
          onEnded={() => {
            setResume(false)
            setMode('end')
          }}
          onError={() => {
            setError(true)
            setMode('cover')
          }}
        >
          <track kind="captions" src={url + '.en.vtt'} srcLang="en" label="English" />
        </video>
        {viewing ? (
          <>
            <h1 className="film-sr">{assignment.title}</h1>
            <button className="exit-film" onClick={back} aria-label="Return to the cover">
              <X />
            </button>
          </>
        ) : (
          <>
            <img
              className="key-art"
              src={ended ? engineerPoster : url + '-poster.webp'}
              fetchPriority="high"
              alt=""
            />
            {!ended && (
              <a className="meet-evan" href={base + 'prologue/'}>
                <span>Prologue</span> Meet Evan <ArrowRight aria-hidden="true" />
              </a>
            )}
            <div className="film-copy">
              <div className="case-kicker">
                <span aria-hidden="true">✦</span> {ended ? 'Maya’s question' : assignment.company}{' '}
                <i />
                {ended ? 'Your turn' : assignment.scenes.length + ' episodes'}
              </div>
              <h1 className={ended ? 'film-sr' : ''}>{assignment.title}</h1>
              {ended ? (
                <>
                  <h2 ref={ending} tabIndex={-1}>
                    “What can I tell her for sure?”
                  </h2>
                  <p>{assignment.intro}</p>
                  <div className="film-actions">
                    <button className="watch-film" onClick={records}>
                      Review the records <ArrowDown />
                    </button>
                    {onAnswer && (
                      <button className="film-secondary" onClick={onAnswer}>
                        {fresh ? 'Answer Maya in your AI' : 'Resume in your AI'} <ArrowRight />
                      </button>
                    )}
                  </div>
                  <div className="film-replays">
                    <button className="replay-film" onClick={() => play(0)}>
                      <RotateCcw /> Replay both films
                    </button>
                    <button className="replay-film" onClick={() => play(secondFilm.start)}>
                      <Play fill="currentColor" /> Replay {secondFilm.title}
                    </button>
                  </div>
                </>
              ) : (
                <>
                  <p>
                    Five nights ago, Nadia told her son they’d be home by dinner. Tonight, the last
                    bus is pulling in.
                  </p>
                  <div className="film-actions">
                    <button
                      ref={watch}
                      className="watch-film"
                      onClick={() => play(resume ? undefined : 0)}
                    >
                      <Play aria-hidden="true" fill="currentColor" />{' '}
                      {resume ? 'Resume film' : 'Play both films'} <span>{runningTime}</span>
                    </button>
                    <button
                      className="film-secondary"
                      aria-expanded={reading}
                      aria-controls={readingId}
                      onClick={() => setReading(!reading)}
                    >
                      <FileText aria-hidden="true" />{' '}
                      {reading ? 'Hide transcript' : 'Read transcript'}
                    </button>
                  </div>
                  <button
                    className="film-chapter"
                    onClick={() => play(secondFilm.start)}
                    aria-label={
                      'Play ' +
                      secondFilm.title +
                      ' from the start. You play Evan, the engineer on call. ' +
                      engineerTime
                    }
                  >
                    <span className="chapter-image">
                      <img src={engineerPoster} alt="" />
                      <Play fill="currentColor" aria-hidden="true" />
                    </span>
                    <span className="chapter-copy">
                      <span>
                        <b>{secondFilm.title}</b> <small>{engineerTime}</small>
                      </span>
                      <span>You play Evan, the engineer on call.</span>
                    </span>
                  </button>
                </>
              )}
              {error && (
                <p className="film-error" role="alert">
                  Playback failed. <a href={reel}>Open the video</a> or read the transcript.
                </p>
              )}
            </div>
          </>
        )}
      </div>
      <section
        className="film-transcript"
        id={readingId}
        hidden={!reading}
        aria-label="Film transcript"
      >
        {reading && (
          <>
            <h2 tabIndex={-1} ref={transcriptHeading}>
              Film transcript
            </h2>
            <p>Two original fictional films. The voices were synthesized locally.</p>
            {chapters.map(({ title, row }, index) => (
              <div key={title}>
                <h3>{title}</h3>
                {transcript.slice(row, chapters[index + 1]?.row).map(([name, line], i) =>
                  name ? (
                    <p key={i}>
                      <strong>{name}</strong> {line}
                    </p>
                  ) : (
                    <p className="action" key={i}>
                      {line}
                    </p>
                  ),
                )}
              </div>
            ))}
            <div className="film-read-actions">
              <button className="primary" onClick={records}>
                Review the records <ArrowDown />
              </button>
              <button
                onClick={() => {
                  setReading(false)
                  watch.current?.focus()
                }}
              >
                Close transcript
              </button>
            </div>
          </>
        )}
      </section>
    </>
  )
}

export function MorningFilm({ obscured }) {
  const video = useRef(null)
  const description = useId()
  const [playing, setPlaying] = useState(false)
  const [failed, setFailed] = useState(false)
  const [watched, setWatched] = useState(false)
  function fail() {
    setPlaying(false)
    setFailed(true)
  }
  const movie = base + 'films/by-the-door'
  const playButton = useRef(null)
  useEffect(() => {
    if (obscured) video.current?.pause()
  }, [obscured])
  useEffect(() => {
    if (playing) video.current?.focus({ preventScroll: true })
  }, [playing])
  function start() {
    const el = video.current
    setPlaying(true)
    if (el.ended) el.currentTime = 0
    el.play().catch((e) => {
      if (e.name !== 'AbortError') fail()
    })
  }
  return (
    <figure className="morning-film">
      <div>
        <video
          ref={video}
          controls={playing}
          playsInline
          preload="none"
          crossOrigin="anonymous"
          src={morning}
          tabIndex={playing ? 0 : -1}
          aria-label="By the Door, the next morning"
          aria-hidden={!playing}
          aria-describedby={description}
          onError={fail}
          onEnded={() => {
            setPlaying(false)
            setWatched(true)
            requestAnimationFrame(() => playButton.current?.focus({ preventScroll: true }))
          }}
        >
          <track kind="captions" src={movie + '.en.vtt'} srcLang="en" label="English" />
        </video>
        {!playing && <img src={movie + '.webp'} alt="" width={1100} height={550} />}
        {!playing && !failed && (
          <button ref={playButton} onClick={start}>
            {watched ? <RotateCcw /> : <Play fill="currentColor" />}{' '}
            {watched ? 'Replay the next morning' : 'Watch the next morning'} <span>0:15</span>
          </button>
        )}
      </div>
      <figcaption
        id={description}
        className={failed ? 'unavailable' : undefined}
        role={failed ? 'alert' : undefined}
      >
        <span>Harbor House · Room 6</span>
        <span className={failed ? undefined : 'film-sr'}>
          In the morning light, Sami and Noor sleep under a quilt. Sami’s red shoes sit by the door
          with the laces undone. Birds sing over a quiet piano.
        </span>
        {failed && <a href={morning}>Open the film separately</a>}
      </figcaption>
    </figure>
  )
}
