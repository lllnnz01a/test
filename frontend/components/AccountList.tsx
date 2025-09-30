'use client'

import useSWR from 'swr'
import axios from 'axios'

interface Account {
  id: number
  display_name?: string | null
  currency: string
  balance: number
  kind: string
}

const fetcher = async (url: string) => {
  try {
    const response = await axios.get(url, { withCredentials: true })
    return response.data as Account[]
  } catch (error) {
    console.warn('Account fetch failed', error)
    return []
  }
}

export function AccountList() {
  const { data } = useSWR<Account[]>(`${process.env.NEXT_PUBLIC_API_BASE}/api/v1/accounts`, fetcher, {
    revalidateOnFocus: false
  })

  if (!data || data.length === 0) {
    return <div className="card">Collega un conto per iniziare.</div>
  }

  return (
    <div className="card space-y-4">
      <div className="flex items-center justify-between">
        <h3 className="text-sm font-semibold uppercase tracking-wide text-slate-400">Conti</h3>
        <button className="rounded-lg bg-brand-500 px-3 py-1.5 text-xs font-semibold text-white shadow">
          + Aggiungi
        </button>
      </div>
      <ul className="space-y-3 text-sm">
        {data.map((account) => (
          <li key={account.id} className="flex items-center justify-between">
            <div>
              <div className="font-medium text-white">{account.display_name ?? `Account ${account.id}`}</div>
              <div className="text-xs uppercase tracking-wide text-slate-500">{account.kind}</div>
            </div>
            <div className="text-right">
              <div className="font-semibold text-slate-100">
                {account.balance.toLocaleString('it-IT', { style: 'currency', currency: account.currency })}
              </div>
            </div>
          </li>
        ))}
      </ul>
    </div>
  )
}
