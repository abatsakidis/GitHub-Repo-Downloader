# GitHub Repo Downloader

Μια μοντέρνα, desktop εφαρμογή Windows που σου επιτρέπει να αναζητάς εύκολα τα δημόσια repositories ενός χρήστη στο GitHub και να τα κατεβάζεις μαζικά στον υπολογιστή σου.

## Χαρακτηριστικά

- **Αναζήτηση:** Εισάγετε οποιοδήποτε GitHub username για να δείτε τα δημόσια repos του.
- **Μαζική Λήψη:** Επιλογή μεμονωμένων repositories ή "Επιλογή Όλων" με ένα κλικ.
- **Εύκολη Αποθήκευση:** Επιλογή τοπικού φακέλου αποθήκευσης μέσω παραθύρου διαλόγου.
- **Modern UI:** Σχεδιασμένο με CustomTkinter για σύγχρονη εμφάνιση (Dark Mode).
- **Cross-Branch Support:** Αυτόματη ανίχνευση για main ή master branch.

## Τεχνολογίες

- Python
- CustomTkinter (για το UI)
- Requests (για την επικοινωνία με το GitHub API)


## Εγκατάσταση

```bash
pip install customtkinter requests
```

## Preview
![Tool Interface](screen/screenshot.jpg)

## Σημειώσεις

- Η εφαρμογή λειτουργεί μόνο για δημόσια repositories.
- Το GitHub API έχει περιορισμό (rate limit), οπότε σε περίπτωση πολλών συνεχόμενων αναζητήσεων ίσως χρειαστεί να περιμένετε λίγα λεπτά.

---
Φτιαγμένο με μεράκι για την κοινότητα των προγραμματιστών.
