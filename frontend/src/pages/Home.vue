<template>
	<div
		class="h-screen flex flex-col bg-white text-gray-900 font-sans antialiased relative overflow-hidden"
	>
		<div
			class="px-5 py-3 border-b border-gray-200 flex justify-between items-center bg-white sticky top-0 z-20"
		>
			<div class="flex items-center gap-4">
				<div class="flex flex-col">
					<h1 class="text-base font-bold text-gray-900 leading-none">Project Master</h1>
					<span class="text-[10px] text-gray-500 font-medium mt-1"
						>Live Database • {{ projects.length }} Records</span
					>
				</div>
				<div class="flex bg-gray-100 p-0.5 rounded-lg border border-gray-200">
					<button
						@click="fullWidth = false"
						:class="
							!fullWidth
								? 'bg-white shadow-sm text-black font-semibold'
								: 'text-gray-500 hover:text-gray-900'
						"
						class="px-3 py-1 text-[11px] rounded-md transition-all"
					>
						Compact
					</button>
					<button
						@click="fullWidth = true"
						:class="
							fullWidth
								? 'bg-white shadow-sm text-black font-semibold'
								: 'text-gray-500 hover:text-gray-900'
						"
						class="px-3 py-1 text-[11px] rounded-md transition-all"
					>
						Fit Screen
					</button>
				</div>
			</div>
			<div class="flex gap-3 items-center">
				<div
					v-if="currentUser"
					class="flex items-center gap-2 mr-2 px-2 py-1 bg-gray-50 rounded-lg border border-gray-100"
				>
					<div
						class="w-5 h-5 rounded bg-gray-900 text-white flex items-center justify-center text-[10px] font-bold"
					>
						{{ getUserInitial() }}
					</div>
					<span class="text-xs font-medium text-gray-700">{{
						getUserDisplayName()
					}}</span>
				</div>
				<button
					@click="refreshData"
					class="px-3 h-8 bg-white border border-gray-300 text-gray-700 rounded-lg text-xs font-semibold hover:bg-gray-50 transition-all flex items-center gap-2"
				>
					<span v-if="loading" class="animate-spin">⟳</span
					><span>{{ loading ? 'Syncing...' : 'Refresh' }}</span>
				</button>
				<button
					@click="showDialog = true"
					class="px-3 h-8 bg-gray-900 text-white rounded-lg text-xs font-semibold hover:bg-black transition-all shadow-sm flex items-center gap-1"
				>
					<span>+</span> New Project
				</button>
			</div>
		</div>

		<div class="flex-1 overflow-auto bg-gray-50">
			<div class="inline-block min-w-full align-top bg-white">
				<table
					class="border-collapse border-0 text-left text-[13px] w-full"
					:class="fullWidth ? 'table-auto' : 'w-auto'"
				>
					<thead class="bg-gray-50 sticky top-0 z-10 shadow-[0_1px_0_#e5e7eb]">
						<tr>
							<th
								class="border-r border-gray-200 px-4 py-2 font-bold text-gray-500 uppercase text-[10px] tracking-wider whitespace-nowrap w-[25%]"
							>
								Project Name
							</th>
							<th
								class="border-r border-gray-200 px-3 py-2 font-bold text-gray-500 uppercase text-[10px] tracking-wider whitespace-nowrap w-[140px]"
							>
								Type
							</th>
							<th
								class="border-r border-gray-200 px-3 py-2 font-bold text-gray-500 uppercase text-[10px] tracking-wider whitespace-nowrap w-[140px]"
							>
								Dept
							</th>
							<th
								class="border-r border-gray-200 px-3 py-2 font-bold text-gray-500 uppercase text-[10px] tracking-wider whitespace-nowrap w-[110px]"
							>
								Status
							</th>
							<th
								class="border-r border-gray-200 px-3 py-2 font-bold text-gray-500 uppercase text-[10px] tracking-wider whitespace-nowrap w-[100px]"
							>
								Priority
							</th>
							<th
								class="border-r border-gray-200 px-3 py-2 font-bold text-gray-500 uppercase text-[10px] tracking-wider whitespace-nowrap w-[120px] text-right"
							>
								Deadline
							</th>
							<th
								class="border-r border-gray-200 px-3 py-2 font-bold text-gray-500 uppercase text-[10px] tracking-wider whitespace-nowrap w-[150px]"
							>
								Progress
							</th>
							<th
								class="border-r border-gray-200 px-3 py-2 font-bold text-gray-500 uppercase text-[10px] tracking-wider whitespace-nowrap w-[120px] text-right"
							>
								Budget
							</th>
						</tr>
					</thead>
					<tbody class="divide-y divide-gray-100">
						<tr
							v-for="project in projects"
							:key="project.name"
							class="group hover:bg-blue-50/50 transition-colors"
						>
							<td class="p-0 border-r border-gray-200 h-10 relative">
								<button
									@click="openSidebar(project)"
									class="w-full h-full text-left px-4 font-semibold text-gray-900 hover:text-blue-600 truncate focus:outline-none flex items-center"
								>
									{{ project.project_name }}
								</button>
							</td>
							<td
								class="p-0 border-r border-gray-200 h-10 relative group bg-white hover:bg-gray-50"
							>
								<div
									class="absolute inset-0 flex items-center px-3 pointer-events-none"
								>
									<span class="text-xs text-gray-700 truncate">{{
										project.project_type || '-'
									}}</span>
								</div>
								<select
									:value="project.project_type"
									@change="
										(e) =>
											handleLinkChange(
												project,
												'project_type',
												e.target.value
											)
									"
									class="w-full h-full opacity-0 cursor-pointer"
								>
									<option value="" disabled>Select Type</option>
									<option v-for="opt in typeOptions" :key="opt" :value="opt">
										{{ opt }}
									</option>
									<option
										value="__NEW__"
										class="font-bold text-blue-600 bg-gray-50"
									>
										+ Create New...
									</option>
								</select>
							</td>
							<td
								class="p-0 border-r border-gray-200 h-10 relative group bg-white hover:bg-gray-50"
							>
								<div
									class="absolute inset-0 flex items-center px-3 pointer-events-none"
								>
									<span class="text-xs text-gray-700 truncate">{{
										project.department || '-'
									}}</span>
								</div>
								<select
									:value="project.department"
									@change="
										(e) =>
											handleLinkChange(project, 'department', e.target.value)
									"
									class="w-full h-full opacity-0 cursor-pointer"
								>
									<option value="" disabled>Select Dept</option>
									<option v-for="opt in deptOptions" :key="opt" :value="opt">
										{{ opt }}
									</option>
									<option
										value="__NEW__"
										class="font-bold text-blue-600 bg-gray-50"
									>
										+ Create New...
									</option>
								</select>
							</td>
							<td
								class="p-0 border-r border-gray-200 h-10 relative bg-white cursor-pointer hover:bg-gray-50"
							>
								<div
									class="absolute inset-0 flex items-center px-3 pointer-events-none"
								>
									<span
										class="px-2 py-0.5 rounded text-[10px] font-bold uppercase border"
										:class="getStatusClass(project.status)"
										>{{ project.status }}</span
									>
								</div>
								<select
									v-model="project.status"
									@change="updateField(project, 'status', project.status)"
									class="w-full h-full opacity-0 cursor-pointer"
								>
									<option value="Open">Open</option>
									<option value="Completed">Completed</option>
									<option value="Cancelled">Cancelled</option>
								</select>
							</td>
							<td
								class="p-0 border-r border-gray-200 h-10 relative bg-white cursor-pointer hover:bg-gray-50"
							>
								<div
									class="absolute inset-0 flex items-center px-3 pointer-events-none text-xs gap-2"
								>
									<div
										class="w-2 h-2 rounded-full"
										:class="getPriorityDot(project.priority)"
									></div>
									<span class="font-medium text-gray-700">{{
										project.priority
									}}</span>
								</div>
								<select
									v-model="project.priority"
									@change="updateField(project, 'priority', project.priority)"
									class="w-full h-full opacity-0 cursor-pointer"
								>
									<option value="High">High</option>
									<option value="Medium">Medium</option>
									<option value="Low">Low</option>
								</select>
							</td>
							<td class="p-0 border-r border-gray-200 h-10 relative">
								<input
									type="date"
									v-model="project.expected_end_date"
									@change="
										updateField(
											project,
											'expected_end_date',
											project.expected_end_date
										)
									"
									class="w-full h-full px-3 text-right bg-transparent border-none outline-none text-gray-600 font-mono text-xs"
								/>
							</td>
							<td
								class="p-0 border-r border-gray-200 h-10 px-3 flex items-center gap-3"
							>
								<div
									class="flex-1 h-1.5 bg-gray-100 rounded-full overflow-hidden border border-gray-200"
								>
									<div
										class="h-full transition-all duration-500"
										:class="getProgressClass(project.percent_complete)"
										:style="{ width: project.percent_complete + '%' }"
									></div>
								</div>
								<input
									type="number"
									v-model.lazy="project.percent_complete"
									@change="
										updateField(
											project,
											'percent_complete',
											project.percent_complete
										)
									"
									class="w-9 text-right bg-transparent border-none outline-none text-[11px] font-mono text-gray-500"
								/>
							</td>
							<td class="p-0 border-r border-gray-200 h-10 relative">
								<input
									type="number"
									v-model.lazy="project.estimated_costing"
									@change="
										updateField(
											project,
											'estimated_costing',
											project.estimated_costing
										)
									"
									class="w-full h-full px-3 text-right bg-transparent border-none outline-none text-gray-900 font-mono text-xs"
								/>
							</td>
						</tr>
					</tbody>
				</table>
			</div>
		</div>

		<div
			v-if="activeProject"
			class="fixed inset-0 bg-gray-900/20 backdrop-blur-[2px] z-40"
			@click="closeSidebar"
		></div>
		<div
			class="fixed top-0 right-0 h-screen w-[500px] bg-white shadow-2xl z-50 transform transition-transform duration-300 ease-in-out border-l border-gray-200 flex flex-col"
			:class="activeProject ? 'translate-x-0' : 'translate-x-full'"
		>
			<div v-if="activeProject" class="flex flex-col h-full">
				<div
					class="px-6 py-6 border-b border-gray-100 flex justify-between items-start bg-white"
				>
					<div class="w-full pr-4">
						<div
							class="text-[10px] font-bold text-gray-400 uppercase tracking-widest mb-2"
						>
							Project Details
						</div>
						<input
							v-model="activeProject.project_name"
							@change="
								updateField(
									activeProject,
									'project_name',
									activeProject.project_name
								)
							"
							class="text-xl font-bold text-gray-900 border-none p-0 w-full bg-transparent"
						/>
					</div>
					<button
						@click="closeSidebar"
						class="text-gray-400 hover:text-gray-900 bg-gray-50 p-1 rounded-full"
					>
						<svg
							width="20"
							height="20"
							viewBox="0 0 24 24"
							fill="none"
							stroke="currentColor"
							stroke-width="2"
						>
							<path d="M18 6L6 18M6 6l12 12" />
						</svg>
					</button>
				</div>
				<div class="flex-1 overflow-y-auto p-8 bg-gray-50/50">
					<div
						class="grid grid-cols-2 gap-6 mb-8 bg-white p-5 rounded-xl border border-gray-200 shadow-sm"
					>
						<div>
							<label
								class="block text-[10px] font-bold text-gray-400 uppercase mb-1.5"
								>Project Type</label
							>
							<select
								:value="activeProject.project_type"
								@change="
									(e) =>
										handleLinkChange(
											activeProject,
											'project_type',
											e.target.value
										)
								"
								class="w-full p-2 bg-gray-50 border border-gray-200 rounded-lg text-sm"
							>
								<option v-for="opt in typeOptions" :key="opt" :value="opt">
									{{ opt }}
								</option>
								<option value="__NEW__">+ New...</option>
							</select>
						</div>
						<div>
							<label
								class="block text-[10px] font-bold text-gray-400 uppercase mb-1.5"
								>Department</label
							>
							<select
								:value="activeProject.department"
								@change="
									(e) =>
										handleLinkChange(
											activeProject,
											'department',
											e.target.value
										)
								"
								class="w-full p-2 bg-gray-50 border border-gray-200 rounded-lg text-sm"
							>
								<option v-for="opt in deptOptions" :key="opt" :value="opt">
									{{ opt }}
								</option>
								<option value="__NEW__">+ New...</option>
							</select>
						</div>
					</div>
					<div>
						<textarea
							v-model="activeProjectNotes"
							@blur="saveNotes"
							placeholder="Add notes..."
							class="w-full h-80 p-5 text-sm text-gray-800 bg-white border border-gray-200 rounded-xl resize-none shadow-sm"
						></textarea>
					</div>
				</div>
			</div>
		</div>

		<div
			v-if="linkDialog.show"
			class="fixed inset-0 bg-black/40 backdrop-blur-sm z-[60] flex items-center justify-center"
		>
			<div class="bg-white rounded-xl shadow-2xl w-[350px] p-6 border border-gray-100">
				<h3 class="text-sm font-bold text-gray-900 mb-2">
					Create New {{ linkDialog.doctype }}
				</h3>
				<input
					v-model="linkDialog.value"
					@keyup.enter="submitNewLink"
					class="w-full bg-gray-50 border border-gray-200 rounded-lg px-4 py-3 text-sm focus:outline-none focus:ring-2 focus:ring-black mb-4"
					placeholder="Enter name..."
					autofocus
				/>
				<div class="flex justify-end gap-3">
					<button
						@click="linkDialog.show = false"
						class="px-3 py-2 text-xs font-semibold text-gray-500 hover:bg-gray-50 rounded-lg"
					>
						Cancel
					</button>
					<button
						@click="submitNewLink"
						class="px-3 py-2 text-xs font-bold text-white bg-black rounded-lg hover:bg-gray-800"
					>
						Create
					</button>
				</div>
			</div>
		</div>

		<div
			v-if="showDialog"
			class="fixed inset-0 bg-black/40 backdrop-blur-sm z-50 flex items-center justify-center"
		>
			<div class="bg-white rounded-xl shadow-2xl w-[400px] p-6 border border-gray-100">
				<h3 class="text-base font-bold text-gray-900 mb-1">New Project</h3>
				<input
					v-model="newProjectName"
					@keyup.enter="createNewProject"
					placeholder="e.g. Website Redesign"
					class="w-full bg-gray-50 border border-gray-200 rounded-lg px-4 py-3 text-sm focus:outline-none focus:ring-2 focus:ring-black mb-6"
					autofocus
				/>
				<div class="flex justify-end gap-3">
					<button
						@click="showDialog = false"
						class="px-4 py-2 text-xs font-semibold text-gray-500 hover:bg-gray-50 rounded-lg"
					>
						Cancel
					</button>
					<button
						@click="createNewProject"
						class="px-4 py-2 text-xs font-bold text-white bg-black rounded-lg hover:bg-gray-800"
					>
						Create Project
					</button>
				</div>
			</div>
		</div>
		<div
			v-if="toastMsg"
			class="fixed bottom-6 right-6 bg-gray-900 text-white px-4 py-3 rounded-xl shadow-2xl text-xs font-medium z-[70] flex items-center gap-3 animate-slide-up"
		>
			<div class="w-2 h-2 bg-green-400 rounded-full"></div>
			{{ toastMsg }}
		</div>
	</div>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const projects = ref([])
const loading = ref(false)
const showDialog = ref(false)
const newProjectName = ref('')
const fullWidth = ref(true)
const toastMsg = ref(null)
const typeOptions = ref([])
const deptOptions = ref([])
const activeProject = ref(null)
const activeProjectNotes = ref('')
const linkDialog = ref({
	show: false,
	doctype: '',
	value: '',
	targetProject: null,
	targetField: '',
})
const currentUser = ref(null)

function getUserDisplayName() {
	return currentUser.value ? currentUser.value.full_name || currentUser.value.name : 'Guest'
}
function getUserInitial() {
	return currentUser.value
		? (currentUser.value.full_name || currentUser.value.name || 'U')[0].toUpperCase()
		: 'G'
}

async function checkAuth() {
	try {
		const res = await fetch('/api/method/frappe.auth.get_logged_user')
		const data = await res.json()
		if (data.message && data.message !== 'Guest') {
			const userRes = await fetch(`/api/resource/User/${data.message}`)
			const userData = await userRes.json()
			currentUser.value = userData.data
			refreshData()
		} else {
			window.location.href =
				'/login?redirect-to=' + encodeURIComponent(window.location.pathname)
		}
	} catch (e) {
		window.location.href = '/login?redirect-to=' + encodeURIComponent(window.location.pathname)
	}
}

async function refreshData() {
	loading.value = true
	try {
		const res = await fetch('/api/method/frappe_grid.api.get_projects')
		const data = await res.json()
		if (data.message) projects.value = data.message
		const types = await fetch(
			`/api/method/frappe_grid.api.get_link_options?doctype=${encodeURIComponent(
				'Project Type'
			)}`
		)
		const depts = await fetch(
			`/api/method/frappe_grid.api.get_link_options?doctype=${encodeURIComponent(
				'Department'
			)}`
		)
		const typeData = await types.json()
		const deptData = await depts.json()
		typeOptions.value = typeData.message || []
		deptOptions.value = deptData.message || []
	} catch (e) {
		showToast('Error loading data')
	} finally {
		loading.value = false
	}
}

// 2-WAY SYNC FIX: Accepts project object to update local state with confirmed server value
async function updateField(project, field, value) {
	try {
		const res = await fetch('/api/method/frappe_grid.api.update_project_cell', {
			method: 'POST',
			headers: {
				'Content-Type': 'application/json',
				'X-Frappe-CSRF-Token': window.frappe?.csrf_token || '',
			},
			body: JSON.stringify({ name: project.name, field, value }),
		})
		const data = await res.json()

		// Critical Fix: Update local state with server response to prevent reverting
		if (
			data.message &&
			data.message.status === 'success' &&
			data.message.value !== undefined
		) {
			project[field] = data.message.value
			showToast('Saved')
		} else {
			// If error, maybe revert? For now just toast
			showToast('Failed to sync')
		}
	} catch (e) {
		showToast('Connection Error')
	}
}

async function createNewProject() {
	if (!newProjectName.value) return
	try {
		await fetch('/api/method/frappe_grid.api.create_project', {
			method: 'POST',
			headers: {
				'Content-Type': 'application/json',
				'X-Frappe-CSRF-Token': window.frappe?.csrf_token || '',
			},
			body: JSON.stringify({ project_name: newProjectName.value }),
		})
		showDialog.value = false
		newProjectName.value = ''
		showToast('Project Created')
		refreshData()
	} catch (e) {
		showToast('Failed to create')
	}
}

function handleLinkChange(project, field, value) {
	if (value === '__NEW__') {
		linkDialog.value = {
			show: true,
			doctype: field === 'department' ? 'Department' : 'Project Type',
			value: '',
			targetProject: project,
			targetField: field,
		}
		return
	}
	project[field] = value
	updateField(project, field, value)
}

async function submitNewLink() {
	if (!linkDialog.value.value) return
	try {
		const res = await fetch('/api/method/frappe_grid.api.create_link_option', {
			method: 'POST',
			headers: {
				'Content-Type': 'application/json',
				'X-Frappe-CSRF-Token': window.frappe?.csrf_token || '',
			},
			body: JSON.stringify({
				doctype: linkDialog.value.doctype,
				value: linkDialog.value.value,
			}),
		})
		const data = await res.json()
		if (data.message) {
			if (linkDialog.value.doctype === 'Department') deptOptions.value.push(data.message)
			else typeOptions.value.push(data.message)
			const p = linkDialog.value.targetProject
			const f = linkDialog.value.targetField

			// Force update local project
			p[f] = data.message
			updateField(p, f, data.message)

			showToast(`${linkDialog.value.doctype} Created`)
			linkDialog.value.show = false
			linkDialog.value.value = ''
		}
	} catch (e) {
		showToast('Failed to create')
	}
}

async function openSidebar(project) {
	activeProject.value = project
	activeProjectNotes.value = 'Loading notes...'
	try {
		const res = await fetch(`/api/resource/Project/${project.name}`)
		const data = await res.json()
		if (data.data) activeProjectNotes.value = data.data.notes || ''
	} catch (e) {
		activeProjectNotes.value = ''
	}
}
function closeSidebar() {
	activeProject.value = null
}
async function saveNotes() {
	if (!activeProject.value) return
	await updateField(activeProject.value, 'notes', activeProjectNotes.value)
}

function showToast(msg) {
	toastMsg.value = msg
	setTimeout(() => (toastMsg.value = null), 2000)
}
function getStatusClass(s) {
	if (s === 'Completed') return 'bg-green-100 text-green-700 border-green-200'
	if (s === 'Cancelled') return 'bg-red-100 text-red-700 border-red-200'
	return 'bg-blue-50 text-blue-700 border-blue-200'
}
function getPriorityDot(p) {
	if (p === 'High') return 'bg-red-500'
	if (p === 'Medium') return 'bg-orange-500'
	return 'bg-gray-400'
}
function getProgressClass(v) {
	if (v === 100) return 'bg-green-500'
	if (v > 50) return 'bg-blue-500'
	return 'bg-gray-900'
}

onMounted(() => {
	checkAuth()
})
</script>

<style scoped>
.animate-spin {
	animation: spin 1s linear infinite;
}
@keyframes spin {
	100% {
		transform: rotate(360deg);
	}
}
.animate-slide-up {
	animation: slideUp 0.3s cubic-bezier(0.16, 1, 0.3, 1);
}
@keyframes slideUp {
	from {
		transform: translateY(20px);
		opacity: 0;
	}
	to {
		transform: translateY(0);
		opacity: 1;
	}
}
</style>
