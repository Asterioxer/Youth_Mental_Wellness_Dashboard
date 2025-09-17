import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "../ui/card"
import { LineChart, Line, XAxis, YAxis, ResponsiveContainer, Tooltip } from "recharts"
import { TrendingUp, Calendar } from "lucide-react"

const moodData = [
  { day: "Mon", mood: 4, label: "Good" },
  { day: "Tue", mood: 3, label: "Okay" },
  { day: "Wed", mood: 5, label: "Great" },
  { day: "Thu", mood: 4, label: "Good" },
  { day: "Fri", mood: 2, label: "Low" },
  { day: "Sat", mood: 4, label: "Good" },
  { day: "Sun", mood: 5, label: "Great" },
]

const moodStats = [
  { label: "Average", value: "4.1", change: "+0.2", isPositive: true },
  { label: "Best Day", value: "Wed", emoji: "😊" },
  { label: "Streak", value: "3 days", emoji: "🔥" },
]

const CustomTooltip = ({ active, payload, label }: any) => {
  if (active && payload && payload.length) {
    const data = payload[0].payload
    return (
      <div className="bg-white p-2 border rounded-lg shadow-lg">
        <p className="text-sm font-medium">{label}</p>
        <p className="text-sm text-blue-600">Mood: {data.label}</p>
      </div>
    )
  }
  return null
}

export function MoodTracker() {
  const currentMood = moodData[moodData.length - 1]

  return (
    <Card className="h-full">
      <CardHeader>
        <CardTitle className="flex items-center gap-2">
          <TrendingUp className="w-5 h-5 text-pink-500" />
          Mood Tracker
        </CardTitle>
        <CardDescription>Your emotional journey this week</CardDescription>
      </CardHeader>
      <CardContent className="space-y-6">
        {/* Current Mood Display */}
        <div className="text-center p-4 bg-gradient-to-r from-pink-50 to-purple-50 rounded-lg">
          <div className="text-3xl mb-2">
            {currentMood.mood === 5 ? "😊" : 
             currentMood.mood === 4 ? "🙂" : 
             currentMood.mood === 3 ? "😐" : 
             currentMood.mood === 2 ? "🙁" : "😢"}
          </div>
          <h3 className="font-medium text-gray-800">Today: {currentMood.label}</h3>
          <p className="text-xs text-gray-600 mt-1">Tap to update your mood</p>
        </div>

        {/* Mood Chart */}
        <div>
          <h4 className="text-sm font-medium mb-3 flex items-center gap-2">
            <Calendar className="w-4 h-4" />
            Weekly trend:
          </h4>
          <div className="h-24">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={moodData}>
                <XAxis 
                  dataKey="day" 
                  axisLine={false}
                  tickLine={false}
                  tick={{ fontSize: 10 }}
                />
                <YAxis hide domain={[1, 5]} />
                <Tooltip content={<CustomTooltip />} />
                <Line 
                  type="monotone" 
                  dataKey="mood" 
                  stroke="#ec4899" 
                  strokeWidth={2}
                  dot={{ fill: "#ec4899", strokeWidth: 2, r: 3 }}
                  activeDot={{ r: 4, fill: "#be185d" }}
                />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Mood Stats */}
        <div className="grid grid-cols-3 gap-3">
          {moodStats.map((stat, index) => (
            <div key={index} className="text-center p-2 bg-gray-50 rounded-md">
              <div className="text-xs text-gray-600 mb-1">{stat.label}</div>
              <div className="font-medium text-sm flex items-center justify-center gap-1">
                {stat.emoji && <span>{stat.emoji}</span>}
                <span>{stat.value}</span>
              </div>
              {stat.change && (
                <div className={`text-xs ${stat.isPositive ? "text-green-600" : "text-red-600"}`}>
                  {stat.change}
                </div>
              )}
            </div>
          ))}
        </div>

        {/* Quick Actions */}
        <div className="flex gap-2">
          <button className="flex-1 p-2 text-xs bg-blue-50 text-blue-700 rounded-md hover:bg-blue-100 transition-colors">
            View History
          </button>
          <button className="flex-1 p-2 text-xs bg-purple-50 text-purple-700 rounded-md hover:bg-purple-100 transition-colors">
            Add Note
          </button>
        </div>
      </CardContent>
    </Card>
  )
}