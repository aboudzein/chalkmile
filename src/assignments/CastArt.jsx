import React from 'react'
import { base } from '../client'

// Same drawings as the film, including the two colleagues on the morning shift.
export function Portrait({ person, large = false }) {
  return (
    <img
      src={base + 'films/' + (large ? 'speaker-' : 'cast-') + person + '.webp'}
      className={(large ? 'story-speaker' : 'portrait') + ' speaker-' + person}
      alt=""
      width={large ? 540 : 336}
      height={large ? 436 : 336}
    />
  )
}
