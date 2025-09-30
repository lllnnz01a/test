import clsx from 'clsx'

interface KpiCardProps {
  title: string
  value: string
  delta?: string
  accent?: 'green' | 'red' | 'blue'
}

const accentMap: Record<Required<KpiCardProps>['accent'], string> = {
  green: 'text-emerald-300 bg-emerald-400/10 ring-emerald-400/30',
  red: 'text-rose-300 bg-rose-400/10 ring-rose-400/30',
  blue: 'text-sky-300 bg-sky-400/10 ring-sky-400/30'
}

export function KpiCard({ title, value, delta, accent = 'blue' }: KpiCardProps) {
  return (
    <div className="card space-y-3">
      <div className="text-sm font-medium text-slate-400">{title}</div>
      <div className="flex items-baseline justify-between">
        <span className="text-3xl font-semibold text-white">{value}</span>
        {delta ? (
          <span
            className={clsx(
              'inline-flex items-center gap-1 rounded-full px-2 py-1 text-xs font-semibold ring-1 ring-inset',
              accentMap[accent]
            )}
          >
            {delta}
          </span>
        ) : null}
      </div>
    </div>
  )
}
