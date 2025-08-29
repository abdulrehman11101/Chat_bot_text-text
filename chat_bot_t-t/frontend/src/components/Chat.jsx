import { useState } from 'react'


export default function Chat(){
const [messages, setMessages] = useState([])
const [input, setInput] = useState("")
const [loading, setLoading] = useState(false)


const send = async () => {
if(!input.trim()) return
const userMsg = { role: 'user', content: input }
setMessages(m => [...m, userMsg])
setInput('')
setLoading(true)
try{
const res = await fetch(import.meta.env.VITE_API_URL ?? 'http://localhost:8000/api/chat', {
method: 'POST',
headers: { 'Content-Type': 'application/json' },
body: JSON.stringify({ message: userMsg.content, history: messages })
})
const data = await res.json()
setMessages(m => [...m, { role: 'assistant', content: data.reply }])
} finally {
setLoading(false)
}
}


return (
<div>
<div className="space-y-2 max-h-96 overflow-auto mb-4">
{messages.map((m, i) => (
<div key={i} className={`p-3 rounded-xl ${m.role==='user' ? 'bg-blue-50' : 'bg-gray-100'}`}>
<div className="text-xs text-gray-500 mb-1">{m.role}</div>
<div>{m.content}</div>
</div>
))}
{loading && <div className="text-sm text-gray-500">Thinking…</div>}
</div>
<div className="flex gap-2">
<input className="flex-1 border rounded-xl px-3 py-2" value={input} onChange={e=>setInput(e.target.value)} placeholder="Say hi" />
<button onClick={send} className="px-4 py-2 rounded-xl bg-black text-white">Send</button>
</div>
</div>
)
}