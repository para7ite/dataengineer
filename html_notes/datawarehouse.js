        // Tab Navigation
        document.querySelectorAll('.nav-link').forEach(link => {
            link.addEventListener('click', (e) => {
                e.preventDefault();
                const target = e.currentTarget.dataset.target;
                document.querySelectorAll('.content-section').forEach(s => s.classList.toggle('active', s.id === target));
                document.querySelectorAll('.nav-link').forEach(l => l.classList.toggle('active', l === link));
            });
        });

        // Theme Toggle
        document.getElementById('theme-toggle').addEventListener('click', () => {
            document.documentElement.classList.toggle('dark');
        });

        // --- My Notes Logic ---
        const notesInput = document.getElementById('notes-input');
        const notesPreview = document.getElementById('notes-preview');
        const saveBtn = document.getElementById('save-notes');

        window.onload = () => {
            const saved = localStorage.getItem('dw_master_notes_full');
            if (saved) {
                notesInput.value = saved;
                notesPreview.innerText = saved;
            }
        };

        saveBtn.addEventListener('click', () => {
            const val = notesInput.value;
            localStorage.setItem('dw_master_notes_full', val);
            notesPreview.innerText = val;
            alert('Notes saved successfully!');
        });

        document.getElementById('copy-clipboard').addEventListener('click', () => {
            navigator.clipboard.writeText(notesInput.value);
            alert('Copied to clipboard!');
        });

        document.getElementById('download-txt').addEventListener('click', () => {
            const blob = new Blob([notesInput.value], { type: 'text/plain' });
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = 'MyDWNotes.txt';
            a.click();
        });

        document.getElementById('clear-all').addEventListener('click', () => {
            if(confirm('Are you sure you want to clear all notes?')) {
                notesInput.value = '';
                notesPreview.innerText = '';
                localStorage.removeItem('dw_master_notes_full');
            }
        });