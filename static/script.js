document.getElementById("generateEmail").addEventListener("click", async () => {

  const company  = document.getElementById("company")
  const industry = document.getElementById("industry")
  const role     = document.getElementById("role")
  const loading  = document.getElementById("loading")
  const card     = document.getElementById("emailCard")

  company.style.border  = ""
  industry.style.border = ""
  role.style.border     = ""

  let valid = true
  if (!company.value.trim())  { company.style.border  = "2px solid red"; valid = false }
  if (!industry.value.trim()) { industry.style.border = "2px solid red"; valid = false }
  if (!role.value.trim())     { role.style.border     = "2px solid red"; valid = false }
  if (!valid) return

  loading.style.display = "flex"
  card.style.display    = "none"

  try {
    const response = await fetch("/generate_email", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ company: company.value, industry: industry.value, role: role.value })
    })

    if (!response.ok) {
      const err = await response.json().catch(() => ({}))
      loading.style.display = "none"
      alert(err.detail || "Something went wrong. Please try again.")
      return
    }

    const data = await response.json()
    loading.style.display = "none"
    card.style.display    = "block"

    document.getElementById("emailSubject").innerText   = data.subject   || ""
    document.getElementById("emailBody").innerText      = data.body      || ""
    document.getElementById("emailSignature").innerText = data.signature || ""

  } catch (err) {
    loading.style.display = "none"
    alert("Network error — please check your connection and try again.")
  }
})


// ── COPY EMAIL BUTTON ──────────────────────────────────────────────────────

document.getElementById("copyEmail").addEventListener("click", () => {
  const subject   = document.getElementById("emailSubject").innerText
  const body      = document.getElementById("emailBody").innerText
  const signature = document.getElementById("emailSignature").innerText
  const text = `Subject: ${subject}\n\n${body}\n\n${signature}`

  navigator.clipboard.writeText(text).then(() => {
    const btn = document.getElementById("copyEmail")
    const original = btn.innerText
    btn.innerText = "Copied ✓"
    setTimeout(() => { btn.innerText = original }, 2000)
  })
})


// ── USE CASE GENERATOR ─────────────────────────────────────────────────────

document.getElementById("generateUsecase").addEventListener("click", async () => {

  console.log("[UC] Button clicked")

  const problem    = document.getElementById("problem")
  const loadingUC  = document.getElementById("loadingUsecase")
  const resultCard = document.getElementById("usecaseCard")

  // Guard: make sure all required DOM elements actually exist
  if (!loadingUC)  { console.error("[UC] MISSING: #loadingUsecase not in DOM"); return }
  if (!resultCard) { console.error("[UC] MISSING: #usecaseCard not in DOM");    return }

  problem.style.border = ""

  if (!problem.value.trim()) {
    problem.style.border = "2px solid red"
    return
  }

  console.log("[UC] Sending problem:", problem.value)

  loadingUC.style.display  = "flex"
  resultCard.style.display = "none"

  try {

    const response = await fetch("/generate_usecase", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ problem: problem.value })
    })

    console.log("[UC] Response status:", response.status)

    if (!response.ok) {
      const err = await response.json().catch(() => ({}))
      loadingUC.style.display = "none"
      console.error("[UC] Server error:", err)
      alert(err.detail || "Something went wrong. Please try again.")
      return
    }

    const data = await response.json()
    console.log("[UC] Data received:", JSON.stringify(data))

    loadingUC.style.display  = "none"
    resultCard.style.display = "block"

    document.getElementById("ucProblemSummary").innerText = data.problem_summary || ""

    const oppsContainer = document.getElementById("ucOpportunities")
    oppsContainer.innerHTML = ""
    ;(data.opportunities || []).forEach((opp, i) => {
      const item = document.createElement("div")
      item.className = "uc-opportunity"
      item.innerHTML = `
        <div class="uc-opp-number">${i + 1}</div>
        <div>
          <strong class="uc-opp-title">${opp.title}</strong>
          <p class="uc-opp-desc">${opp.description}</p>
        </div>
      `
      oppsContainer.appendChild(item)
    })

    document.getElementById("ucBusinessImpact").innerText = data.business_impact || ""

    console.log("[UC] Done — card should now be visible")

  } catch (err) {
    loadingUC.style.display = "none"
    console.error("[UC] Exception caught:", err)
    alert("Network error — please check your connection and try again.")
  }

})