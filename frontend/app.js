document.addEventListener("DOMContentLoaded", () => {
    // State
    let currentTeam = null;
    let currentCases = [];
    let selectedCaseId = null;

    // DOM Elements - Navigation
    const navDashboard = document.getElementById('nav-dashboard');
    const backToDashboard = document.getElementById('back-to-dashboard');
    const landingView = document.getElementById('landing-view');
    const teamView = document.getElementById('team-view');

    // DOM Elements - KPIs
    const kpiTotal = document.getElementById('kpi-total');
    const kpiCritical = document.getElementById('kpi-critical');
    const kpiBreached = document.getElementById('kpi-breached');

    // DOM Elements - Detail Pane
    const noSelection = document.getElementById('no-selection');
    const issueDetails = document.getElementById('issue-details');
    
    // Initial Load
    fetchDashboardData();

    // Event Listeners
    navDashboard.addEventListener('click', (e) => {
        e.preventDefault();
        showDashboard();
    });

    backToDashboard.addEventListener('click', (e) => {
        e.preventDefault();
        showDashboard();
    });

    document.querySelectorAll('.team-card').forEach(card => {
        card.addEventListener('click', () => {
            const team = card.getAttribute('data-team');
            openTeamView(team);
        });
    });

    // Functions
    function showDashboard() {
        landingView.classList.add('active');
        teamView.classList.remove('active');
        navDashboard.classList.add('active');
        fetchDashboardData();
    }

    function openTeamView(team) {
        currentTeam = team;
        landingView.classList.remove('active');
        teamView.classList.add('active');
        navDashboard.classList.remove('active');
        document.getElementById('team-view-title').textContent = `${team} Queue`;
        
        // Reset selection
        selectedCaseId = null;
        renderDetailPane();
        
        fetchTeamData(team);
    }

    async function fetchDashboardData() {
        try {
            const res = await fetch('/api/complaints');
            const data = await res.json();
            
            // Calculate KPIs
            let criticalCount = 0;
            let breachedCount = 0;
            const teamCounts = {
                "Finance Team": 0,
                "IT Support": 0,
                "Logistics Team": 0,
                "Customer Service": 0
            };

            const now = new Date();

            data.forEach(c => {
                if (c.priority === 'Critical') criticalCount++;
                if (new Date(c.sla_deadline) < now) breachedCount++;
                if (teamCounts[c.team_routed_to] !== undefined) {
                    teamCounts[c.team_routed_to]++;
                }
            });

            kpiTotal.textContent = data.length;
            kpiCritical.textContent = criticalCount;
            kpiBreached.textContent = breachedCount;

            for (const [team, count] of Object.entries(teamCounts)) {
                const el = document.getElementById(`count-${team}`);
                if(el) el.textContent = `${count} cases`;
            }

        } catch (e) {
            console.error("Failed to load dashboard data", e);
        }
    }

    async function fetchTeamData(team) {
        const issueList = document.getElementById('issue-list');
        issueList.innerHTML = '<div class="loading-state">Loading cases...</div>';
        
        try {
            const res = await fetch(`/api/complaints?team=${encodeURIComponent(team)}`);
            currentCases = await res.json();
            renderMasterList();
        } catch (e) {
            console.error("Failed to load team data", e);
            issueList.innerHTML = '<div class="empty-state">Error loading cases</div>';
        }
    }

    function renderMasterList() {
        const issueList = document.getElementById('issue-list');
        issueList.innerHTML = '';

        if (currentCases.length === 0) {
            issueList.innerHTML = '<div class="empty-state">No active cases</div>';
            return;
        }

        currentCases.forEach(c => {
            const div = document.createElement('div');
            div.className = `list-item ${c.id === selectedCaseId ? 'selected' : ''}`;
            div.onclick = () => selectCase(c.id);
            
            div.innerHTML = `
                <div class="item-header">
                    <span class="item-customer">${c.customer_name}</span>
                    <span class="badge priority-${c.priority}">${c.priority}</span>
                </div>
                <div class="item-text">${c.text}</div>
            `;
            issueList.appendChild(div);
        });
    }

    function selectCase(id) {
        selectedCaseId = id;
        renderMasterList(); // re-render to update selected styling
        renderDetailPane();
    }

    function renderDetailPane() {
        if (!selectedCaseId) {
            noSelection.style.display = 'block';
            issueDetails.classList.add('hidden');
            return;
        }

        const caseData = currentCases.find(c => c.id === selectedCaseId);
        if (!caseData) return;

        noSelection.style.display = 'none';
        issueDetails.classList.remove('hidden');

        document.getElementById('detail-customer').textContent = caseData.customer_name;
        
        const priorityBadge = document.getElementById('detail-priority');
        priorityBadge.textContent = caseData.priority;
        priorityBadge.className = `badge priority-${caseData.priority}`;
        
        document.getElementById('detail-category').textContent = caseData.category;
        
        document.getElementById('detail-id').textContent = caseData.id;
        document.getElementById('detail-created').textContent = new Date(caseData.created_at).toLocaleString();
        
        const slaLabel = document.getElementById('detail-sla');
        slaLabel.textContent = new Date(caseData.sla_deadline).toLocaleString();
        
        const now = new Date();
        if (new Date(caseData.sla_deadline) < now) {
            slaLabel.style.color = 'var(--priority-critical)';
            slaLabel.textContent += " (Breached)";
        } else {
            slaLabel.style.color = 'var(--text-main)';
        }

        document.getElementById('detail-status').textContent = caseData.status;
        document.getElementById('detail-text').textContent = caseData.text;
    }
});
