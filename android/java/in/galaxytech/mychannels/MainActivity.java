package in.galaxytech.mychannels;
import android.app.Activity;import android.content.Intent;import android.net.Uri;import android.os.Bundle;import android.webkit.*;
/** The owner's app page in a window of its own. The page is encrypted; the password stays on the phone. Every other link opens in its own app or in Chrome. */
public class MainActivity extends Activity{
  static final String HOME="https://wealthwiztamil.github.io/new-channels/";WebView w;
  void out(String u){try{startActivity(new Intent(Intent.ACTION_VIEW,Uri.parse(u)));}catch(Exception e){}}
  static boolean mine(String u){String p=u.split("[?#]")[0];return p.equals(HOME)||p.equals(HOME+"index.html");}
  @Override protected void onCreate(Bundle b){super.onCreate(b);w=new WebView(this);setContentView(w);WebSettings s=w.getSettings();s.setJavaScriptEnabled(true);s.setDomStorageEnabled(true);s.setAllowFileAccess(false);s.setAllowContentAccess(false);s.setUserAgentString(s.getUserAgentString()+" MyChannelsApp/1");
    w.setWebChromeClient(new WebChromeClient());
    w.setWebViewClient(new WebViewClient(){
      @Override public boolean shouldOverrideUrlLoading(WebView v,WebResourceRequest r){String u=r.getUrl().toString();if(mine(u))return false;if(u.startsWith("https://"))out(u);return true;}
      @Override public void onReceivedError(WebView v,WebResourceRequest r,WebResourceError e){if(r.isForMainFrame())v.loadDataWithBaseURL(null,"<meta name=viewport content='width=device-width'><body style='font:18px sans-serif;padding:40px 24px'><h2>No internet</h2><p>Check the connection.</p><p><a href='"+HOME+"' style='display:inline-block;background:#007a4a;color:#fff;padding:14px 24px;border-radius:10px;text-decoration:none'>Try again</a></p>","text/html","utf-8",HOME);}
    });
    w.setDownloadListener((u,a,c,m,l)->{if(u.startsWith("https://"))out(u);});
    if(b==null||w.restoreState(b)==null)w.loadUrl(HOME);}
  @Override protected void onSaveInstanceState(Bundle b){super.onSaveInstanceState(b);w.saveState(b);}
  @Override protected void onPause(){super.onPause();w.onPause();}
  @Override protected void onResume(){super.onResume();w.onResume();}
  @Override public void onBackPressed(){w.evaluateJavascript("window.goBack?goBack():false",v->{if(!"true".equals(v))finish();});}
}
