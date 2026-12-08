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
    // Mismo correo en los últimos 30 minutos = la misma persona (primero envía
    // nombre y correo, luego opcionalmente su WhatsApp). No crea otra fila:
    // completa país y WhatsApp en la fila existente.
    var last = sh.getLastRow();
    if (last > 1) {
      var startRow = Math.max(2, last - 20);
      var recent = sh.getRange(startRow, 1, last - startRow + 1, 3).getValues();
      var now = new Date().getTime();
      for (var i = recent.length - 1; i >= 0; i--) {
        var t = new Date(recent[i][0]).getTime();
        if (String(recent[i][2]).toLowerCase() === String(d.correo).toLowerCase() && now - t < 30 * 60 * 1000) {
          if (d.whatsapp) {
            var row = startRow + i;
            sh.getRange(row, 4).setValue(d.pais || '');
            sh.getRange(row, 5).setNumberFormat('@').setValue(d.whatsapp);
          }
          enviarABrevo_(d, r);
          return ContentService.createTextOutput(JSON.stringify({ ok: true, actualizado: !!d.whatsapp })).setMimeType(ContentService.MimeType.JSON);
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
    enviarABrevo_(d, r);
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

/**
 * Envía el lead a Brevo (lista de leads del test). Si Brevo falla, la fila de la hoja
 * ya quedó guardada: el error solo se registra y no interrumpe nada.
 * La clave de Brevo NO va en el código: Configuración del proyecto > Propiedades del
 * script: BREVO_API_KEY (obligatoria) y BREVO_LIST_ID (número de la lista).
 */
function enviarABrevo_(d, r) {
  try {
    var props = PropertiesService.getScriptProperties();
    var key = props.getProperty('BREVO_API_KEY');
    var lista = parseInt(props.getProperty('BREVO_LIST_ID'), 10);
    if (!key || !lista || !d.correo) return;
    var attrs = {
      FIRSTNAME: String(d.nombre || '').split(' ')[0],
      PERFIL: r.perfil || '',
      BLOQUE: r.bloque || '',
      RITMO: r.ritmo || '',
      PAIS: d.pais || ''
    };
    if (d.whatsapp) attrs.WHATSAPP = String(d.whatsapp);
    UrlFetchApp.fetch('https://api.brevo.com/v3/contacts', {
      method: 'post',
      contentType: 'application/json',
      headers: { 'api-key': key, accept: 'application/json' },
      payload: JSON.stringify({ email: String(d.correo).toLowerCase(), attributes: attrs, listIds: [lista], updateEnabled: true }),
      muteHttpExceptions: true
    });
  } catch (err) {
    console.error('Brevo: ' + err);
  }
}
