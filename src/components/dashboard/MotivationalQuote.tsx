import { Card, CardContent } from "../ui/card"
import { Button } from "../ui/button"
import { RefreshCw, Heart } from "lucide-react"
import { useState } from "react"

const quotes = [
  {
    text: "The greatest revolution of our generation is the discovery that human beings, by changing the inner attitudes of their minds, can change the outer aspects of their lives.",
    author: "William James"
  },
  {
    text: "Your mental health is a priority. Your happiness is essential. Your self-care is a necessity.",
    author: "Unknown"
  },
  {
    text: "It's okay to not be okay. It's not okay to stay that way.",
    author: "Unknown"
  },
  {
    text: "Healing isn't about erasing your scars, but learning to see them as proof of your strength.",
    author: "Unknown"
  },
  {
    text: "You are braver than you believe, stronger than you seem, and smarter than you think.",
    author: "A.A. Milne"
  }
]

export function MotivationalQuote() {
  const [currentQuoteIndex, setCurrentQuoteIndex] = useState(0)
  const [isLiked, setIsLiked] = useState(false)

  const nextQuote = () => {
    setCurrentQuoteIndex((prev) => (prev + 1) % quotes.length)
    setIsLiked(false)
  }

  const currentQuote = quotes[currentQuoteIndex]

  return (
    <Card className="bg-gradient-to-br from-amber-50 via-orange-50 to-red-50 border-amber-200/50">
      <CardContent className="p-6">
        <div className="text-center space-y-4">
          <div className="w-12 h-12 bg-gradient-to-r from-amber-400 to-orange-500 rounded-full flex items-center justify-center mx-auto">
            <span className="text-2xl">💭</span>
          </div>
          
          <div className="space-y-3">
            <blockquote className="text-gray-800 font-medium leading-relaxed">
              "{currentQuote.text}"
            </blockquote>
            <p className="text-sm text-gray-600">— {currentQuote.author}</p>
          </div>

          <div className="flex items-center justify-center gap-3 pt-2">
            <Button
              variant="ghost"
              size="sm"
              onClick={() => setIsLiked(!isLiked)}
              className={`gap-2 ${isLiked ? 'text-red-500' : 'text-gray-500'}`}
            >
              <Heart className={`w-4 h-4 ${isLiked ? 'fill-current' : ''}`} />
              {isLiked ? 'Loved' : 'Love this'}
            </Button>
            
            <Button
              variant="ghost"
              size="sm"
              onClick={nextQuote}
              className="gap-2 text-gray-500 hover:text-gray-700"
            >
              <RefreshCw className="w-4 h-4" />
              New Quote
            </Button>
          </div>
        </div>
      </CardContent>
    </Card>
  )
}