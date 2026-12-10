package studio.luce.retrobooth;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.Context;
import android.content.SharedPreferences;
import android.os.SystemClock;
import android.text.InputType;
import android.util.Base64;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.TextView;
import androidx.webkit.JavaScriptReplyProxy;
import org.json.JSONObject;
import java.security.MessageDigest;
import java.security.SecureRandom;
import javax.crypto.SecretKeyFactory;
import javax.crypto.spec.PBEKeySpec;
import java.util.Arrays;

/** Native kiosk access guard, not protection against rooted devices/OS administrators. */
final class StaffGate {
    private final Activity host;
    private final SharedPreferences prefs;
    private long until;
    private boolean dialogOpen;
    StaffGate(Activity host){this.host=host;prefs=host.getSharedPreferences("retrobooth_staff_v1",Context.MODE_PRIVATE);}
    boolean unlocked(){return until>SystemClock.elapsedRealtime();}
    void lock(){until=0;}
    private static byte[] derive(char[] pin,byte[] salt) throws Exception {
        PBEKeySpec spec=new PBEKeySpec(pin,salt,120000,256);
        try{return SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256").generateSecret(spec).getEncoded();}finally{spec.clearPassword();}
    }
    static void reply(JavaScriptReplyProxy proxy,String id,String error){
        try{JSONObject out=new JSONObject().put("id",id);if(error!=null)out.put("error",error);proxy.postMessage(out.toString());}catch(Exception ignored){}
    }
    private EditText input(){EditText v=new EditText(host);v.setSingleLine(true);v.setInputType(InputType.TYPE_CLASS_NUMBER|InputType.TYPE_NUMBER_VARIATION_PASSWORD);v.setHint("6–10 digit PIN");return v;}
    void handle(JSONObject message,JavaScriptReplyProxy proxy){
        String id=message.optString("id"),op=message.optString("op");if(!id.matches("[a-f0-9]{32}"))return;
        if("storage".equals(op)){try{proxy.postMessage(new JSONObject().put("id",id).put("freeBytes",new android.os.StatFs(host.getFilesDir().getAbsolutePath()).getAvailableBytes()).toString());}catch(Exception e){reply(proxy,id,"Storage unavailable.");}return;}
        if("lock".equals(op)){lock();reply(proxy,id,null);return;}
        if(!"unlock".equals(op)){reply(proxy,id,"Unknown staff request.");return;}
        if(dialogOpen){reply(proxy,id,"PIN prompt already open.");return;}
        if(System.currentTimeMillis()<prefs.getLong("lockUntil",0)){reply(proxy,id,"Staff PIN temporarily locked.");return;}
        boolean create=!prefs.contains("hash");dialogOpen=true;
        LinearLayout body=new LinearLayout(host);body.setOrientation(LinearLayout.VERTICAL);body.setPadding(32,8,32,8);
        TextView notice=new TextView(host);notice.setText(create?"Create a staff PIN before using this kiosk. Keep it securely. No default PIN.":"Enter the staff PIN to access configuration and recordings.");body.addView(notice);
        EditText first=input();body.addView(first);EditText second=input();if(create){second.setHint("Confirm PIN");body.addView(second);}
        AlertDialog dialog=new AlertDialog.Builder(host).setTitle(create?"Set RetroBooth staff PIN":"Staff access").setView(body).setNegativeButton("Cancel",(d,w)->reply(proxy,id,"Cancelled.")).setPositiveButton(create?"Save PIN":"Unlock",(d,w)->{
            char[] pin=first.getText().toString().toCharArray();
            try{
                if(!new String(pin).matches("[0-9]{6,10}"))throw new IllegalArgumentException("Use 6–10 digits.");
                boolean ok;
                if(create){if(!first.getText().toString().equals(second.getText().toString()))throw new IllegalArgumentException("PINs did not match.");byte[] salt=new byte[16];new SecureRandom().nextBytes(salt);ok=prefs.edit().putString("salt",Base64.encodeToString(salt,Base64.NO_WRAP)).putString("hash",Base64.encodeToString(derive(pin,salt),Base64.NO_WRAP)).commit();}
                else{byte[] salt=Base64.decode(prefs.getString("salt",""),Base64.NO_WRAP),expected=Base64.decode(prefs.getString("hash",""),Base64.NO_WRAP);ok=MessageDigest.isEqual(expected,derive(pin,salt));}
                if(!ok){int count=prefs.getInt("failures",0)+1;prefs.edit().putInt("failures",count>=5?0:count).putLong("lockUntil",count>=5?System.currentTimeMillis()+60000:0).commit();reply(proxy,id,"Incorrect PIN or save failed.");return;}
                prefs.edit().remove("failures").remove("lockUntil").commit();until=SystemClock.elapsedRealtime()+120000;reply(proxy,id,null);
            }catch(Exception e){reply(proxy,id,"PIN not accepted or saved.");}finally{Arrays.fill(pin,'\0');first.setText("");second.setText("");}
        }).setOnCancelListener(d->reply(proxy,id,"Cancelled.")).create();
        dialog.setOnDismissListener(d->dialogOpen=false);dialog.show();
    }
}
