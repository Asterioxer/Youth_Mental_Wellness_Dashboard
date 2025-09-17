import { Sun, Moon, Cloud } from "lucide-react"

export function WelcomeHeader() {
  const currentHour = new Date().getHours()
  const getGreeting = () => {
    if (currentHour < 12) return { text: "Good morning", icon: Sun }
    if (currentHour < 17) return { text: "Good afternoon", icon: Sun }
    if (currentHour < 20) return { text: "Good evening", icon: Cloud }
    return { text: "Good night", icon: Moon }
  }

  const greeting = getGreeting()
  const GreetingIcon = greeting.icon

  return (
    <div className="mb-8">
      <div className="flex items-center gap-3 mb-4">
        <GreetingIcon className="w-6 h-6 text-yellow-500" />
        <div>
          <h1 className="text-2xl font-bold text-gray-900">{greeting.text}, John!</h1>
          <p className="text-gray-600">How are you feeling today? Let's check in with yourself.</p>
        </div>
      </div>
      
      <div className="grid grid-cols-3 gap-4 p-4 bg-gradient-to-r from-blue-50 to-purple-50 rounded-xl">
        <div className="text-center">
          <div className="text-2xl font-bold text-blue-600">7</div>
          <div className="text-xs text-gray-600">Day Streak</div>
        </div>
        <div className="text-center">
          <div className="text-2xl font-bold text-green-600">42</div>
          <div className="text-xs text-gray-600">Journal Entries</div>
        </div>
        <div className="text-center">
          <div className="text-2xl font-bold text-purple-600">4.2</div>
          <div className="text-xs text-gray-600">Avg Mood</div>
        </div>
      </div>
    </div>
  )
}