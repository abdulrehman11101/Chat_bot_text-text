import Chat from './components/Chat'
export default function App(){
return (
<div className="min-h-screen flex items-center justify-center p-4">
<div className="w-full max-w-2xl bg-white rounded-2xl shadow p-6">
<h1 className="text-2xl font-bold mb-4">Chatbot (Groq)</h1>
<Chat />
</div>
</div>
)
}