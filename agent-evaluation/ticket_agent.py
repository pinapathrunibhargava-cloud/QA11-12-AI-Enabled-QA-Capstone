class TicketSupportAgent:

    def process_ticket(self, ticket):

        trajectory = []

        trajectory.append("Receive customer ticket")

        text = ticket.lower()

        if "payment" in text or "transaction" in text:
            category = "Payment"
            trajectory.append("Classify ticket as Payment")

        elif "login" in text or "password" in text:
            category = "Account"
            trajectory.append("Classify ticket as Account")

        elif "delivery" in text or "order" in text:
            category = "Delivery"
            trajectory.append("Classify ticket as Delivery")

        elif "refund" in text:
            category = "Refund"
            trajectory.append("Classify ticket as Refund")

        else:
            category = "General"
            trajectory.append("Classify ticket as General")

        if any(word in text for word in ["urgent", "critical", "immediately"]):
            priority = "High"
        elif any(word in text for word in ["not working", "failed", "error"]):
            priority = "Medium"
        else:
            priority = "Low"

        trajectory.append(f"Assign priority: {priority}")

        response = (
            f"Your {category} ticket has been received. "
            f"Priority: {priority}. Our support team will review it."
        )

        trajectory.append("Generate customer response")
        trajectory.append("Complete ticket processing")

        return {
            "category": category,
            "priority": priority,
            "response": response,
            "trajectory": trajectory
        }


if __name__ == "__main__":

    agent = TicketSupportAgent()

    result = agent.process_ticket(
        "My payment failed during checkout."
    )

    print("TICKET AGENT RESULT")
    print(result)