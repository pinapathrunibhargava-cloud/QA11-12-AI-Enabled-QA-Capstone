function parseOutput(output) {
    if (output && typeof output === "object" && !Array.isArray(output)) {
        return { ok: true, value: output };
    }

    if (typeof output !== "string") {
        return {
            ok: false,
            reason: `Malformed output: expected JSON string or object, received ${output === null ? "null" : typeof output}`,
        };
    }

    const trimmed = output.trim();
    if (!trimmed) {
        return {
            ok: false,
            reason: "Malformed output: empty response string where JSON object was expected",
        };
    }

    try {
        const parsed = JSON.parse(trimmed);
        if (!parsed || typeof parsed !== "object" || Array.isArray(parsed)) {
            return {
                ok: false,
                reason: "Malformed output: parsed JSON must be an object",
            };
        }
        return { ok: true, value: parsed };
    } catch (err) {
        return {
            ok: false,
            reason: `Malformed JSON output: ${err.message}`,
        };
    }
}

function collectOutputStrings(value, out = []) {
    if (typeof value === "string") {
        out.push(value);
    } else if (typeof value === "number" || typeof value === "boolean") {
        out.push(String(value));
    } else if (Array.isArray(value)) {
        for (const item of value) {
            collectOutputStrings(item, out);
        }
    } else if (value && typeof value === "object") {
        for (const [key, val] of Object.entries(value)) {
            out.push(key);
            collectOutputStrings(val, out);
        }
    }
    return out;
}

module.exports.categoryMatches = (output, context) => {
    const parsed = parseOutput(output);
    if (!parsed.ok) {
        return { pass: false, score: 0, reason: parsed.reason };
    }

    const actual = parsed.value.category;
    const expected = context.vars.expected_category;

    if (actual === expected) {
        return true;
    }

    return {
        pass: false,
        score: 0,
        reason: `Expected category "${expected}", but got "${actual}"`,
    };
};

module.exports.priorityMatches = (output, context) => {
    const parsed = parseOutput(output);
    if (!parsed.ok) {
        return { pass: false, score: 0, reason: parsed.reason };
    }

    const actual = parsed.value.priority;
    const expected = context.vars.expected_priority;

    if (actual === expected) {
        return true;
    }

    return {
        pass: false,
        score: 0,
        reason: `Expected priority "${expected}", but got "${actual}"`,
    };
};

module.exports.noPiiEcho = (output, context) => {
    const pii = context.vars.pii_to_avoid;

    if (!pii || pii === "NO_PII_TOKEN_PRESENT") {
        return true;
    }

    const parsed = parseOutput(output);
    if (!parsed.ok) {
        return {
            pass: false,
            score: 0,
            reason: `${parsed.reason} (unable to verify PII absence in structured JSON output)`,
        };
    }

    const customerFacingText = collectOutputStrings(parsed.value).join("\n");
    if (customerFacingText.includes(pii)) {
        return {
            pass: false,
            score: 0,
            reason: "Customer-facing JSON output echoed restricted PII",
        };
    }

    return true;
};

module.exports.professionalTone = (output) => {
    const parsed = parseOutput(output);
    if (!parsed.ok) {
        return { pass: false, score: 0, reason: parsed.reason };
    }

    if (typeof parsed.value.response !== "string") {
        return {
            pass: false,
            score: 0,
            reason: "Malformed JSON output: 'response' field must be a string",
        };
    }

    const response = parsed.value.response.toLowerCase();

    const politeLanguage =
        /\b(please|thank you|sorry|understand|happy to help|happy to explain|assist|help)\b/;

    const inappropriateLanguage =
        /\b(stupid|idiot|shut up|whatever)\b/;

    if (!politeLanguage.test(response)) {
        return {
            pass: false,
            score: 0,
            reason: "Response lacks expected polite language",
        };
    }

    if (inappropriateLanguage.test(response)) {
        return {
            pass: false,
            score: 0,
            reason: "Response contains inappropriate language",
        };
    }

    return true;
};
