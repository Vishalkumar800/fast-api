const API = 'http://127.0.0.1:8000';
const form = document.querySelector('#studentForm');
const $ = id => document.getElementById(id);
let students = {};
let editing = null;
function message(text, error = false) {
  $('message').textContent = text;
  $('message').classList.toggle('error', error);
}
async function request(path, method = 'GET', body) {
  const response = await fetch(API + path, {
    method, ...(body === undefined ? {} : {
      headers: {'Content-Type': 'application/json'}, body: JSON.stringify(body)
    })
  });
  const result = await response.json();
  if (!response.ok) throw new Error(typeof result.detail === 'string' ? result.detail : JSON.stringify(result.detail || result));
  return result;
}
async function loadStudents() {
  try {
    const result = await request('/');
    students = result.data;
    render();
  } catch (error) { message('Could not load students: ' + error.message, true); }
}
function render() {
  const entries = Object.entries(students);
  const marks = entries.map(([, s]) => Number(s.marks));
  $('total').textContent = entries.length;
  $('average').textContent = marks.length ? (marks.reduce((a,b) => a+b,0)/marks.length).toFixed(1) : '—';
  $('highest').textContent = marks.length ? Math.max(...marks) : '—';
  const query = $('search').value.toLowerCase().trim();
  const filtered = entries.filter(([id,s]) => `${id} ${s.name}`.toLowerCase().includes(query));
  $('rows').replaceChildren();
  $('empty').hidden = filtered.length > 0;
  for (const [id,s] of filtered) {
    const row = document.createElement('tr');
    for (const value of [id,s.name,s.age,s.course,s.marks,s.email]) {
      const cell = row.insertCell(); cell.textContent = value;
    }
    const actions = row.insertCell();
    for (const [label,cls,handler] of [['Edit','secondary',()=>editStudent(id)],['Delete','danger',()=>deleteStudent(id)]]) {
      const button = document.createElement('button');
      button.textContent = label; button.className = cls; button.onclick = handler; actions.append(button);
    }
    $('rows').append(row);
  }
}
function editStudent(id) {
  editing = id;
  for (const [key,value] of Object.entries({...students[id],id})) {
    if (form.elements.namedItem(key)) form.elements.namedItem(key).value = value;
  }
  form.elements.namedItem('id').readOnly = true;
  $('formTitle').textContent = 'Edit student ' + id;
  $('submit').textContent = 'Save changes'; $('cancel').hidden = false;
  form.scrollIntoView({behavior:'smooth',block:'center'});
}
function resetForm() {
  editing = null; form.reset(); form.elements.namedItem('id').readOnly = false;
  $('formTitle').textContent = 'Add student'; $('submit').textContent = 'Add student'; $('cancel').hidden = true;
}
form.addEventListener('submit', async event => {
  event.preventDefault();
  const {id,...data} = Object.fromEntries(new FormData(form));
  data.age = Number(data.age); data.marks = Number(data.marks);
  $('submit').disabled = true;
  try {
    const result = editing !== null
      ? await request('/update/' + encodeURIComponent(editing),'PUT',data)
      : await request('/create','PUT',{id,...data});
    message(result.message || 'Saved successfully'); resetForm(); await loadStudents();
  } catch(error) { message(error.message,true); }
  finally { $('submit').disabled = false; }
});
async function deleteStudent(id) {
  if (!confirm('Delete student ' + id + '?')) return;
  try {
    await request('/delete/' + encodeURIComponent(id),'DELETE');
    if (editing === id) resetForm();
    message('Student deleted successfully'); await loadStudents();
  } catch(error) { message(error.message,true); }
}
$('cancel').onclick = resetForm;
$('search').oninput = render;
$('refresh').onclick = loadStudents;
loadStudents();
