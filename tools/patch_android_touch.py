from pathlib import Path

p = Path("segagenesisrecomp/platform/android/java/org/genesisrecompiled/GameActivity.java")
if not p.is_file():
    raise SystemExit(f"Android activity source not found at expected submodule path: {p}")
s = p.read_text()

old_setup = """        key(pad,"Up",KeyEvent.KEYCODE_DPAD_UP,Gravity.BOTTOM|Gravity.LEFT,60,110);
        key(pad,"Down",KeyEvent.KEYCODE_DPAD_DOWN,Gravity.BOTTOM|Gravity.LEFT,60,0);
        key(pad,"Left",KeyEvent.KEYCODE_DPAD_LEFT,Gravity.BOTTOM|Gravity.LEFT,0,55);
        key(pad,"Right",KeyEvent.KEYCODE_DPAD_RIGHT,Gravity.BOTTOM|Gravity.LEFT,120,55);
        key(pad,"A",KeyEvent.KEYCODE_Z,Gravity.BOTTOM|Gravity.RIGHT,140,20);
        key(pad,"B",KeyEvent.KEYCODE_X,Gravity.BOTTOM|Gravity.RIGHT,70,55);
        key(pad,"C",KeyEvent.KEYCODE_C,Gravity.BOTTOM|Gravity.RIGHT,0,90);
        key(pad,"Start",KeyEvent.KEYCODE_ENTER,Gravity.BOTTOM|Gravity.CENTER_HORIZONTAL,0,0);
        key(pad,"Menu",KeyEvent.KEYCODE_ESCAPE,Gravity.TOP|Gravity.LEFT,0,0);"""

new_setup = """        // Larger invisible touch targets surround the artwork; the clusters sit
        // inward from the display edges so thumbs do not have to reach the corners.
        key(pad,"UP",KeyEvent.KEYCODE_DPAD_UP,Gravity.BOTTOM|Gravity.LEFT,112,166);
        key(pad,"DOWN",KeyEvent.KEYCODE_DPAD_DOWN,Gravity.BOTTOM|Gravity.LEFT,112,22);
        key(pad,"LEFT",KeyEvent.KEYCODE_DPAD_LEFT,Gravity.BOTTOM|Gravity.LEFT,40,94);
        key(pad,"RIGHT",KeyEvent.KEYCODE_DPAD_RIGHT,Gravity.BOTTOM|Gravity.LEFT,184,94);
        key(pad,"A",KeyEvent.KEYCODE_Z,Gravity.BOTTOM|Gravity.RIGHT,40,22);
        key(pad,"B",KeyEvent.KEYCODE_X,Gravity.BOTTOM|Gravity.RIGHT,112,94);
        key(pad,"C",KeyEvent.KEYCODE_C,Gravity.BOTTOM|Gravity.RIGHT,184,166);
        key(pad,"START",KeyEvent.KEYCODE_ENTER,Gravity.BOTTOM|Gravity.CENTER_HORIZONTAL,0,42);
        key(pad,"MENU",KeyEvent.KEYCODE_ESCAPE,Gravity.TOP|Gravity.LEFT,18,18);
        // Custom-feature buttons stay in a dedicated row at the TOP-RIGHT.
        // 80x72dp touch targets leave MENU clear on the top-left.
        // F7 = save-state browser, F8 = rewind, Tab = hold for fast-forward.
        key(pad,"STATES",KeyEvent.KEYCODE_F7,Gravity.TOP|Gravity.RIGHT,168,8);
        key(pad,"REWIND",KeyEvent.KEYCODE_F8,Gravity.TOP|Gravity.RIGHT,88,8);
        key(pad,"FAST",KeyEvent.KEYCODE_TAB,Gravity.TOP|Gravity.RIGHT,8,8);"""

if s.count(old_setup) != 1:
    raise SystemExit(f"Expected one original touch-control layout block; found {s.count(old_setup)}.")
s = s.replace(old_setup, new_setup, 1)

if s.count("    private void key(FrameLayout pad,") != 1 or s.count("    private void release()") != 1:
    raise SystemExit("Expected unique key() and release() methods; refusing to patch.")
start = s.index("    private void key(FrameLayout pad,")
end = s.index("    private void release()", start)
new_key = """    private void key(FrameLayout pad,String text,int code,int gravity,int side,int bottom) {
        // Wrapper is the hitbox (96x88dp); the visible button is only 64x52dp.
        // This makes presses forgiving without drawing oversized controls.
        FrameLayout hitbox=new FrameLayout(this);
        hitbox.setFocusable(false);
        hitbox.setClickable(true);
        boolean top=(gravity&Gravity.VERTICAL_GRAVITY_MASK)==Gravity.TOP;
        int hitW=top?80:96, hitH=top?72:88;
        FrameLayout.LayoutParams pos=new FrameLayout.LayoutParams(dp(hitW),dp(hitH),gravity);
        if((gravity&Gravity.HORIZONTAL_GRAVITY_MASK)==Gravity.RIGHT)pos.rightMargin=dp(side);
        else if((gravity&Gravity.HORIZONTAL_GRAVITY_MASK)==Gravity.LEFT)pos.leftMargin=dp(side);
        if(top)pos.topMargin=dp(bottom); else pos.bottomMargin=dp(bottom);
        pad.addView(hitbox,pos);
        if((gravity&Gravity.HORIZONTAL_GRAVITY_MASK)==Gravity.CENTER_HORIZONTAL)
            hitbox.setTranslationX((float)dp(side));

        Button button=new Button(this);
        button.setText(text);
        button.setTextSize(11);
        button.setAllCaps(true);
        button.setAlpha(.58f);
        button.setFocusable(false);
        button.setClickable(false);
        FrameLayout.LayoutParams art=new FrameLayout.LayoutParams(dp(top?56:64),dp(top?44:52),Gravity.CENTER);
        hitbox.addView(button,art);

        hitbox.setOnTouchListener((v,event) -> {
            int action=event.getActionMasked();
            if(action==MotionEvent.ACTION_DOWN) {
                if(held.add(code))onNativeKeyDown(code);
                button.setPressed(true);
            } else if(action==MotionEvent.ACTION_UP || action==MotionEvent.ACTION_CANCEL) {
                if(held.remove(code))onNativeKeyUp(code);
                button.setPressed(false);
            }
            return true;
        });
    }
"""
s = s[:start] + new_key + s[end:]

p.write_text(s)
print("Patched Android touch layout, expanded hitboxes, and added States/Rewind/Fast buttons.")
