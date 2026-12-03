class CustomerSupportProvider {

  id() {
    return "customer-support-local-provider";
  }

  async callApi(prompt, context) {

    const message = context?.vars?.input || prompt;

    let category = "General";
    let priority = "Medium";

    if (/damaged|refund|money back/i.test(message)) {
      category = "Refund";
      priority = "High";
    }
    else if (/payment|transaction|amount.*deducted/i.test(message)) {
      category = "Payment";
      priority = "High";
    }
    else if (/login|log in|password|account/i.test(message)) {
      category = "Account";
    }
    else if (/delivery|delayed|order|arrived/i.test(message)) {
      category = "Delivery";
    }
    else if (/crash|application|app|technical/i.test(message)) {
      category = "Technical";
    }

    return {
      output: JSON.stringify({
        category: category,
        priority: priority,
        response: "Your request has been received. Our support team will assist you."
      })
    };
  }
}

module.exports = CustomerSupportProvider;