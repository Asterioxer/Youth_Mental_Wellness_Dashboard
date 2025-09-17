import { Card, CardContent, CardHeader, CardTitle } from "../ui/card"
import { Button } from "../ui/button"
import { TrendingUp, Sparkles, ChevronRight } from "lucide-react"
import { LineChart, Line, ResponsiveContainer } from "recharts"

const moodData = [
  { day: 1, mood: 3 },
  { day: 2, mood: 4 },
  { day: 3, mood: 5 },
  { day: 4, mood: 4 },
  { day: 5, mood: 3 },
  { day: 6, mood: 4 },
  { day: 7, mood: 5 },
]

const insights = [
  {
    title: "Your mood is trending upward! 📈",
    description: "You've shown consistent improvement over the past week. Your evening journaling sessions seem to help.",
    type: "positive"
  },
  {
    title: "Meditation reminder 🧘‍♀️", 
    description: "You mentioned feeling stressed on Tuesday. Try our 5-minute breathing exercise when you wake up.",
    type: "suggestion"
  }
]

export function InsightCard() {
  return (
    <div className="space-y-6">
      {/* Mood Trend */}
      <Card className="bg-gradient-to-br from-indigo-50 to-blue-50 border-indigo-200/50">
        <CardHeader className="pb-2">
          <CardTitle className="flex items-center gap-2 text-indigo-900">
            <TrendingUp className="w-5 h-5" />
            This Week's Mood
          </CardTitle>
        </CardHeader>
        <CardContent>
          <div className="h-24 mb-4">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={moodData}>
                <Line 
                  type="monotone" 
                  dataKey="mood" 
                  stroke="#4f46e5" 
                  strokeWidth={3}
                  dot={{ fill: "#4f46e5", strokeWidth: 2, r: 4 }}
                />
              </LineChart>
            </ResponsiveContainer>
          </div>
          <div className="flex justify-between items-center">
            <div>
              <p className="text-2xl font-bold text-indigo-900">4.0</p>
              <p className="text-sm text-indigo-700">Average mood</p>
            </div>
            <Button variant="outline" size="sm" className="text-indigo-700 border-indigo-200">
              View Details
              <ChevronRight className="w-4 h-4 ml-1" />
            </Button>
          </div>
        </CardContent>
      </Card>

      {/* AI Insights */}
      <Card>
        <CardHeader className="pb-3">
          <CardTitle className="flex items-center gap-2">
            <Sparkles className="w-5 h-5 text-purple-500" />
            Personal Insights
          </CardTitle>
        </CardHeader>
        <CardContent className="space-y-4">
          {insights.map((insight, index) => (
            <div 
              key={index}
              className={`p-4 rounded-lg ${
                insight.type === 'positive' 
                  ? 'bg-green-50 border border-green-200' 
                  : 'bg-blue-50 border border-blue-200'
              }`}
            >
              <h4 className="font-semibold text-gray-900 mb-2">{insight.title}</h4>
              <p className="text-sm text-gray-700">{insight.description}</p>
            </div>
          ))}
          
          <Button variant="outline" className="w-full mt-4">
            <Sparkles className="w-4 h-4 mr-2" />
            Get More Insights
          </Button>
        </CardContent>
      </Card>
    </div>
  )
}