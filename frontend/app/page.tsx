import { AccountList } from '@/components/AccountList'
import { KpiCard } from '@/components/KpiCard'

const kpis = [
  { title: 'Patrimonio netto', value: '€ 1.245.600', delta: '+4.8% vs 30g fa', accent: 'green' as const },
  { title: 'Liquidità', value: '€ 245.800', delta: '-2.3% vs 30g fa', accent: 'red' as const },
  { title: 'Allocazione crypto', value: '18%', delta: '+1.1% vs 30g fa', accent: 'blue' as const }
]

export default function HomePage() {
  return (
    <main className="mx-auto flex min-h-screen max-w-6xl flex-col gap-6 px-6 py-10">
      <header className="flex flex-col gap-3 md:flex-row md:items-end md:justify-between">
        <div>
          <p className="text-sm uppercase tracking-wide text-brand-300">Benvenuto</p>
          <h1 className="text-4xl font-semibold text-white">Tutto il tuo patrimonio, in un unico posto.</h1>
          <p className="mt-2 max-w-xl text-sm text-slate-400">
            Collega le tue banche, exchange e asset manuali per avere una vista unica su saldi, movimenti e
            performance. L&apos;AI risponde a domande come «quanto ho speso in carburante a luglio?».
          </p>
        </div>
        <button className="h-11 rounded-xl bg-brand-500 px-6 text-sm font-semibold text-white shadow-lg shadow-brand-500/40">
          Avvia collegamento
        </button>
      </header>

      <section className="grid gap-4 md:grid-cols-3">
        {kpis.map((kpi) => (
          <KpiCard key={kpi.title} {...kpi} />
        ))}
      </section>

      <section className="grid gap-6 lg:grid-cols-3">
        <div className="lg:col-span-2 space-y-4">
          <div className="card h-64">
            <h2 className="text-lg font-semibold text-white">Andamento patrimonio</h2>
            <p className="mt-2 text-sm text-slate-400">
              Sparkline placeholder: integrare con chart.js / nivo per mostrare trend giornaliero.
            </p>
          </div>
          <div className="card h-80">
            <h2 className="text-lg font-semibold text-white">Chat AI</h2>
            <p className="mt-2 text-sm text-slate-400">
              Qui apparirà l&apos;assistant: domande in linguaggio naturale con function calling su dati normalizzati.
            </p>
          </div>
        </div>
        <AccountList />
      </section>
    </main>
  )
}
