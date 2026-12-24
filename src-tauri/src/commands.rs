#[tauri::command]
pub fn say_hi(name: &str) -> String {
    format!("你好啊！{}，新挑战，来不来?", name)
}
