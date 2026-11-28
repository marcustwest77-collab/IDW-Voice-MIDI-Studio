#pragma once
#include <JuceHeader.h>
#include <juce_video/juce_video.h>
#include <functional>

// Owns only the intro media player, never the Workstation or its audio device.
class IDWStartupIntro final : public juce::DocumentWindow, private juce::Timer {
public:
    explicit IDWStartupIntro(std::function<void()> finished)
        : juce::DocumentWindow("IDW Voice MIDI Studio", juce::Colours::black,
                               juce::DocumentWindow::closeButton),
          onFinished(std::move(finished)) {
        setUsingNativeTitleBar(true);
        setContentNonOwned(&content, true);
        centreWithSize(520, 720);
        content.skip.onClick = [this] { finish(); };
        content.video.onPlaybackStopped = [this] { finish(); };
        content.video.onErrorOccurred = [this](const juce::String&) { finish(); };
    }
    ~IDWStartupIntro() override {
        stopTimer();
        content.video.onPlaybackStopped = nullptr;
        content.video.onErrorOccurred = nullptr;
        content.video.closeVideo();
        clearContentComponent();
    }
    bool start(const juce::File& file) {
        if (!file.existsAsFile() || file.getSize() <= 0)
            return false;
        if (content.video.load(file).failed())
            return false;
        // A hard deadline also covers stalled or unsupported media.
        startTimer(12000);
        setVisible(true);
        content.video.play();
        return true;
    }
    bool disableNextTime() const { return content.disable.getToggleState(); }
    void closeButtonPressed() override { finish(); }
private:
    struct Content final : juce::Component {
        juce::VideoComponent video{false};
        juce::TextButton skip{"Skip Intro"};
        juce::ToggleButton disable{"Do not show at startup"};
        Content() {
            addAndMakeVisible(video);
            addAndMakeVisible(skip);
            addAndMakeVisible(disable);
            setSize(520, 720);
        }
        void paint(juce::Graphics& g) override { g.fillAll(juce::Colours::black); }
        void resized() override {
            auto area = getLocalBounds().reduced(12);
            auto controls = area.removeFromBottom(44);
            skip.setBounds(controls.removeFromRight(130));
            disable.setBounds(controls);
            video.setBounds(area);
        }
    } content;
    std::function<void()> onFinished;
    bool finishing = false;
    void timerCallback() override { finish(); }
    void finish() {
        if (finishing) return;
        finishing = true;
        stopTimer();
        // Defer deletion of the window until after the player callback returns.
        auto safe = juce::Component::SafePointer<IDWStartupIntro>(this);
        juce::MessageManager::callAsync([safe] {
            if (safe != nullptr) {
                auto callback = safe->onFinished;
                if (callback) callback();
            }
        });
    }
};
