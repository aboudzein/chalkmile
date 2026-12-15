import { assignment, simulatedPay } from '../../supabase/functions/learn/assignments/journal.mjs'

const euro = new Intl.NumberFormat('en', {
  style: 'currency',
  currency: 'EUR',
  maximumFractionDigits: 0,
})
export const money = (value) => euro.format(value)

export function payNotice(before, after) {
  if (after <= before) return ''
  const amount = simulatedPay(after).earned - simulatedPay(before).earned
  return (
    '+' +
    money(amount) +
    ' simulated pay. ' +
    (after === assignment.scenes.length
      ? 'Story complete.'
      : 'Episode ' + (after + 1) + ' unlocked.')
  )
}
