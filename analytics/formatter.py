from typing import Any


class AnalyticsFormatter:

    @staticmethod
    def format(question: str, result: Any) -> str:

        q = question.lower()

        if "revenue" in q:

            return f"""
## 📊 Revenue Summary

💰 Total Revenue : ₹{result:,.2f}
"""

        elif "customer" in q:

            return f"""
## 👥 Customer Summary

Total Customers : {result:,}
"""

        elif "subscription" in q:

            return f"""
## 📦 Subscription Summary

Total Subscriptions : {result:,}
"""

        elif "payment" in q:

            return f"""
## 💳 Payment Summary

Total Payments : ₹{result:,.2f}
"""

        else:

            return f"""
## ✅ Analytics Result

{result}
"""