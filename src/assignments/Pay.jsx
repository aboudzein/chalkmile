import React from 'react'
import { ArrowRight, ChevronRight, Check, NotebookPen } from 'lucide-react'
import { assignment, simulatedPay } from '../../supabase/functions/learn/assignments/journal.mjs'
import { money } from './payFormat.mjs'
import './pay.css'

export function Coin() {
  return (
    <svg
      className="pay-coin"
      aria-hidden="true"
      viewBox="0 0 28 28"
      fill="none"
      strokeLinejoin="round"
    >
      <path fill="#d98421" stroke="#aa581a" strokeWidth="1.2" d="M26 12v3a12 12 0 0 1-24 0v-3Z" />
      <circle cx="14" cy="12.6" r="11.6" fill="#ffcd60" stroke="#ba6c1f" strokeWidth="1.2" />
      <circle cx="14" cy="12.6" r="8.4" fill="#f9b038" stroke="#ffe9a7" strokeWidth="1.3" />
      <path
        d="M14 5.5Q15.5 11 21 12.5Q15.5 14 14 19.5Q12.5 14 7 12.5Q12.5 11 14 5.5Z"
        fill="#9e4918"
      />
    </svg>
  )
}

function PayArt() {
  return (
    <svg aria-hidden="true" viewBox="0 0 252 163" className="salary-art">
      <ellipse cx="130" cy="149" rx="103" ry="9" fill="#0a3a30" />
      <g stroke="#412f21" strokeWidth="1.7" strokeLinejoin="round" strokeLinecap="round">
        <path d="M21 66L90 12Q101 3 111 12L184 66V146H21Z" fill="#dda259" />
        <path d="M20 67L75 42H127L184 67L98 121Z" fill="#b87535" stroke="none" />
        <g transform="rotate(-8 93 90)">
          <path d="M46 29H155V126H46Z" fill="#ffe8b5" />
          <path d="M53 23H162V126H53Z" fill="#fffcf2" />
          <path
            d="M75 31Q76 39 84 40Q76 41 75 49Q74 41 66 40Q74 39 75 31"
            fill="#1b6950"
            stroke="none"
          />
          <path
            d="M94 40H124M94 46H112M66 61H107M66 69H139M66 77H105"
            stroke="#6f9380"
            strokeWidth="3"
          />
          <path d="M114 61H146M129 77H146" stroke="#d6a04f" strokeWidth="3" />
        </g>
        <path d="M21 66L102 117L184 66V139Q184 146 177 146H28Q21 146 21 139Z" fill="#ffd478" />
        <path
          d="M21 141L93 96Q101 91 110 96L183 141Q182 147 174 147H29Q23 147 21 141Z"
          fill="#ffbe54"
        />
        <path d="M34 139H142" stroke="#ffe59e" strokeWidth="3" />
        {[0, 1, 2, 3].map((i) => (
          <g key={i} transform={'translate(176 ' + (138 - 9 * i) + ')'}>
            <path fill="#e7912b" d="M-29 -2V7A29 8 0 0 0 29 7V-2Z" />
            <ellipse cy="-2" rx="29" ry="8" fill="#ffcf57" />
            <path stroke="#ffd572" d="M-19 6v4m6-3v4m5-3v4m7-4v4" />
          </g>
        ))}
        <g transform="translate(209 121) rotate(13)">
          <circle r="29" fill="#e49130" />
          <circle cx="4" cy="-2" r="28" fill="#ffd066" />
          <circle cx="4" cy="-2" r="22" stroke="#ffe8a6" strokeWidth="2.6" fill="#ffb634" />
          <path d="M4-19Q7-5 21-2Q7 1 4 15Q1 1-13-2Q1-5 4-19" fill="#b75f1e" stroke="none" />
        </g>
      </g>
      <path
        fill="#ffe093"
        d="M197 16Q199 29 211 31Q199 33 197 46Q195 33 183 31Q195 29 197 16M218 44Q219 52 226 53Q219 54 218 62Q217 54 210 53Q217 52 218 44M20 21Q21 30 31 31Q21 32 20 41Q19 32 9 31Q19 30 20 21"
      />
    </svg>
  )
}

export function PaySlip({ journal, sample, choose, open }) {
  const { position, history } = journal
  const { earned, contract_total, next_payment } = simulatedPay(position)
  const current = assignment.scenes[position]
  const paid = history.filter((n) => n.status === 'resolved')
  return (
    <section className="payslip" aria-label="Northstar simulated earnings">
      <div className="record-intro">
        <div>
          <div className="case-kicker">
            <span className="northmark">✦</span>Northstar · {assignment.role}
          </div>
          <h1>{sample ? 'Nora’s payslip' : 'Your payslip'}</h1>
          <p>
            Each resolved issue earns a payment in the story. This salary is fictional and has no
            cash value.
          </p>
        </div>
        {history.length > 0 && (
          <button onClick={() => open('journal')}>
            <NotebookPen />
            Read journal
          </button>
        )}
      </div>
      <div className="salary-top">
        <div>
          <span>Simulated pay earned</span>
          <strong>{money(earned)}</strong>
          <p>
            {position} of {assignment.scenes.length} issues resolved · {money(contract_total)} for
            the full assignment
          </p>
        </div>
        <PayArt />
      </div>
      <div className="salary-layout">
        <div className="pay-statement">
          <div className="statement-heading">
            <h2>Payment history</h2>
            <span>EUR</span>
          </div>
          {paid.length === 0 && (
            <div className="empty-pay">
              <Coin />
              <h3>Your first payment</h3>
              <p>
                Work through Maya’s request in your AI. When you save your first decision, your
                payment will appear here.
              </p>
            </div>
          )}
          {paid.map(({ message, at, summary }, i) => {
            const { episode } = assignment.scenes[i]
            return (
              <details key={message}>
                <summary>
                  <span className="pay-receipt">
                    <Check />
                  </span>
                  <span>
                    <small>
                      Episode {i + 1}
                      {at &&
                        ' · ' + new Date(at).toLocaleDateString(undefined, { dateStyle: 'medium' })}
                    </small>
                    <b>{episode.achievement}</b>
                  </span>
                  <strong>+{money(episode.pay)}</strong>
                  <ChevronRight aria-hidden="true" />
                </summary>
                <div>
                  <p>{summary}</p>
                  <button className="link" onClick={() => choose(i)}>
                    Revisit episode {i + 1} <ArrowRight />
                  </button>
                </div>
              </details>
            )
          })}
          <div className="salary-total">
            <b>Total earned</b>
            <strong>{money(earned)}</strong>
          </div>
        </div>
        <aside className="salary-next">
          <div className="case-kicker">
            <Coin />
            {current ? 'Next payment' : 'Paid in full'}
          </div>
          {current && <strong>{money(next_payment)}</strong>}
          <h3>{current ? current.episode.title : 'All issues resolved'}</h3>
          <p>
            {current
              ? current.episode.goal
              : 'Every decision is in the journal. Look back at how the approach changed along the way.'}
          </p>
          <button className="link" onClick={() => (current ? choose(position) : open('mastery'))}>
            {current ? 'Go to episode ' + (position + 1) : 'View mastery'}
            <ArrowRight />
          </button>
        </aside>
      </div>
      <p className="pay-fine">
        Pauses save your place. Only the first resolution of each issue earns pay. Mastery is based
        on the reasoning you demonstrate.
      </p>
    </section>
  )
}
