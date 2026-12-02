/**
 * Recibe los datos del formulario del test y los agrega como una fila nueva
 * en la hoja "Leads · Test Primer Producto Digital (Milzium)".
 *
 * Pasos (5 minutos):
 * 1. Abre la hoja de Google Sheets de leads.
 * 2. Menú Extensiones > Apps Script. Borra lo que haya y pega este archivo completo.
 * 3. Guarda. Pulsa Implementar > Nueva implementación > tipo "Aplicación web".
 *    - Ejecutar como: Yo
 *    - Quién tiene acceso: Cualquier persona
 * 4. Autoriza los permisos cuando los pida y copia la "URL de la aplicación web".
 * 5. Pega esa URL en la variable LEAD_WEBHOOK del archivo 02_quiz_funnel.html.
 */
var SHEET_ID = '1pcuxxpHikPlzyBMQLCy0yQHYFLGJ48131It6_km7-bE';

function doPost(e) {
  var lock = LockService.getScriptLock();
  try {
    lock.waitLock(10000);
    var d = JSON.parse(e.postData.contents);
    var r = d.resultado || {};
    var sh = SpreadsheetApp.openById(SHEET_ID).getSheets()[0];
    // Evita duplicados por reenvío: mismo correo en los últimos 10 minutos.
    var last = sh.getLastRow();
    if (last > 1) {
      var recent = sh.getRange(Math.max(2, last - 20), 1, Math.min(21, last - 1), 3).getValues();
      var now = new Date().getTime();
      for (var i = 0; i < recent.length; i++) {
        var t = new Date(recent[i][0]).getTime();
        if (String(recent[i][2]).toLowerCase() === String(d.correo).toLowerCase() && now - t < 10 * 60 * 1000) {
          return ContentService.createTextOutput(JSON.stringify({ ok: true, duplicado: true })).setMimeType(ContentService.MimeType.JSON);
        }
      }
    }
    sh.appendRow([
      d.fecha || new Date().toISOString(),
      d.nombre || '',
      d.correo || '',
      d.pais || '',
      '',                             // WhatsApp se escribe abajo como texto
      r.perfil || '',
      r.bloque || '',
      r.ritmo || '',
      r.nivel_ia || '',
      r.area || '',
      r.mercado || '',
      r.inversion || '',
      d.consentimiento ? 'Sí' : 'No'
    ]);
    // Formato texto para que "+57..." no se convierta en fórmula o número.
    sh.getRange(sh.getLastRow(), 5).setNumberFormat('@').setValue(d.whatsapp || '');
    return ContentService.createTextOutput(JSON.stringify({ ok: true })).setMimeType(ContentService.MimeType.JSON);
  } catch (err) {
    return ContentService.createTextOutput(JSON.stringify({ ok: false, error: String(err) })).setMimeType(ContentService.MimeType.JSON);
  } finally {
    lock.releaseLock();
  }
}

function doGet() {
  return ContentService.createTextOutput('Webhook de leads activo.');
}
