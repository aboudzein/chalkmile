import React, { lazy, Suspense } from 'react'
import { signInReturn } from './client'
import Assignment from './assignments/Assignment'

const Courses = lazy(() => import('./App'))

// Keep existing course, level-map and OAuth links working. Load the large course
// catalogue only when a learner actually wants the independent reference courses.
export default function Home() {
  const params = new URLSearchParams(location.search)
  const reference = signInReturn
    ? signInReturn.destination !== 'assignment'
    : params.has('course') || location.hash === '#map'
  if (!reference) return <Assignment />
  return (
    <Suspense fallback={<p className="loading-study">Opening your course…</p>}>
      <Courses />
    </Suspense>
  )
}
